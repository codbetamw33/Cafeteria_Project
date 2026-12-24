# Links Front_end.html to Back_end.py.
# Run this file and the page opens in your browser. Press Ctrl+C to stop it.
# Back_end.py is only read, never changed.
import ast
import json
import threading
import uuid
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARROWS = {"ArrowUp": "↑", "ArrowDown": "↓", "ArrowLeft": "←", "ArrowRight": "→"}


class Problem(Exception):
    """Something to tell the customer, such as not enough cash."""


class NoMoreAnswers(Exception):
    """Back_end.py asked again because it did not accept the last answer."""


def load_backend():
    """Load the menu, prices and functions of Back_end.py.

    Running the whole file would start its questions in the terminal, so this keeps
    the imports, functions and plain values, and skips the lines that do something.
    """
    path = HERE / "Back_end.py"
    tree = ast.parse(path.read_bytes(), str(path))

    def keep(node):
        if isinstance(node, ast.Assign):
            return not any(isinstance(part, ast.Call) for part in ast.walk(node.value))
        return isinstance(node, (ast.Import, ast.ImportFrom, ast.FunctionDef))

    tree.body = [node for node in tree.body if keep(node)]
    backend = {}
    exec(compile(tree, str(path), "exec"), backend)
    return backend


class Order:
    """One customer's order, with its own copy of Back_end.py."""

    def __init__(self):
        self.backend = load_backend()
        self.cart = self.backend["cart"]
        self.paid = False
        self.lock = threading.Lock()

    def ask(self, function, answers, *args):
        """Run a Back_end.py function that uses input(), typing the answers for it.

        Returns (its result, the lines it printed). The result is NoMoreAnswers if
        the function wanted another answer.
        """
        answers = iter(answers)
        printed = []

        def type_answer(prompt=""):
            for answer in answers:
                return answer
            raise NoMoreAnswers

        self.backend["input"] = type_answer
        self.backend["print"] = lambda *parts: printed.append(" ".join(map(str, parts)))
        try:
            return self.backend[function](*args), printed
        except NoMoreAnswers:
            return NoMoreAnswers, printed

    def extras(self, item):
        return self.backend.get(item + "Extras", {})  # BurgerExtras, PizzaExtras

    def customize(self, item, extra):
        """Name and price of one item. extra is the option number, 0 for none."""
        name, extra_price = item, 0
        if self.extras(item):
            answers = ["yes", str(extra)] if extra else ["no"]
            result, printed = self.ask("customize", answers, item, self.extras(item))
            if result is NoMoreAnswers:
                raise Problem(printed[-1])
            name, extra_price = result
        return name, self.backend["Prices"][item] + extra_price

    def menu(self):
        prices = self.backend["Prices"]
        return {
            category: [{"name": item, "price": f"{prices[item]:.2f}"} for item in items if item in prices]
            for category, items in self.backend["menu"].items()
        }

    def summary(self):
        tax_rate = self.backend["Tax"]
        subtotal, tax, total = self.backend["calculate_total"](self.cart, tax_rate)
        return {
            "lines": [{"name": n, "quantity": q, "price": f"{p:.2f}"} for n, q, p in self.cart],
            "subtotal": f"{subtotal:.2f}",
            "tax": f"{tax:.2f}",
            "taxLabel": f"Tax ({tax_rate * 100:g}%)",
            "total": f"{total:.2f}",
        }

    # What the page can ask for

    def progress(self, keys):
        """How many keys of the secret code are right so far, for the page's build-up."""
        code = self.backend["KONAMI"]
        typed = "".join(ARROWS.get(key, key.upper()) for key in keys)
        step = max(n for n in range(len(code) + 1) if typed.endswith(code[:n]))
        return {"step": step, "of": len(code)}

    def unlock(self, code=None):
        """POST /api/unlock reveals the special without adding it to the cart."""
        if self.paid:
            raise Problem("This order is already paid.")
        name = self.backend["GOLD_BURGER"]
        first = name not in self.backend["Prices"]
        if not self.backend["unlock_gold"](code):
            raise Problem("Incorrect code.")
        return {
            "unlocked": True,
            "firstUnlock": first,
            "category": "Lunch",
            "item": {"name": name, "price": f'{self.backend["Prices"][name]:.2f}'},
            "menu": self.menu(),
        }

    def add(self, item, quantity, extra=None):
        if self.paid:
            raise Problem("This order is already paid.")
        if item not in self.backend["Prices"]:
            raise Problem(f"Sorry, we don't have {item} on the menu.")
        if quantity.strip().lower() == "no":
            raise Problem("FYM NO??? PLEASE put an actual number now.")
        try:
            quantity = int(quantity)
        except ValueError:
            quantity = 0
        if quantity <= 0:
            raise Problem("Please enter a valid quantity greater than 0.")

        add_to_cart = self.backend["add_to_cart"]
        if self.extras(item) and extra is None:
            # The page shows these choices, then sends the same request with the extra.
            choices = [("No extras", 0), *self.extras(item).items()]
            return {"choose": [
                {"name": name, "price": price,
                 "total": f"{add_to_cart([], item, quantity, self.customize(item, number)[1]):.2f}"}
                for number, (name, price) in enumerate(choices)
            ]}

        name, price = self.customize(item, extra)
        added = add_to_cart(self.cart, name, quantity, price)
        joke = "wow youre so funny... " if quantity == 67 else ""
        return {"message": f"{joke}Added {quantity} {name} for {added:.2f} SAR"}

    def remove(self, index):
        if self.paid:
            raise Problem("This order is already paid.")
        if not 0 <= index < len(self.cart):
            raise Problem("That item doesn't exist in your cart.")
        self.backend["remove_from_cart"](self.cart, index)
        return {}

    def pay(self, method, cash=""):
        if self.paid:
            raise Problem("This order is already paid.")
        if not self.cart:
            raise Problem("Your cart is empty!")
        total = self.backend["calculate_total"](self.cart, self.backend["Tax"])[2]
        answers = ["card"] if method == "card" else ["cash", cash.replace("٫", ".")]
        result, printed = self.ask("checkout", answers, total)
        # Cash: the first line is the answer, because checkout() also prints
        # "Invalid payment method." after it. Card: the last line is the answer.
        message = printed[-1] if method == "card" else printed[0]
        if result is NoMoreAnswers:
            raise Problem(message)
        self.paid = True
        return {"message": message}


orders = {}


class Page(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.reply(200, "text/html; charset=utf-8", (HERE / "Front_end.html").read_bytes())
        else:
            self.reply(404, "text/plain", b"Not found")

    def do_POST(self):
        request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        action = self.path.removeprefix("/api/")
        order_id = request.pop("order", None)

        if action == "start":
            order_id = uuid.uuid4().hex
            order = orders[order_id] = Order()
            return self.reply_json(200, {"id": order_id, "menu": order.menu(), **order.summary()})

        order = orders.get(order_id)
        if order is None or action not in ("add", "remove", "pay", "unlock", "progress"):
            return self.reply_json(404, {"problem": "This order is gone because Server.py was restarted. Refresh the page."})
        with order.lock:
            try:
                answer = getattr(order, action)(**request)
            except Problem as problem:
                return self.reply_json(400, {"problem": str(problem)})
            self.reply_json(200, {**answer, **order.summary()})

    def reply_json(self, status, data):
        self.reply(status, "application/json", json.dumps(data).encode())

    def reply(self, status, kind, body):
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass  # keep the terminal quiet


class Server(ThreadingHTTPServer):
    allow_reuse_address = False  # on Windows, True would let two servers share a port


def main():
    load_backend()  # show a mistake in Back_end.py right away
    for port in range(8000, 8010):
        try:
            server = Server(("127.0.0.1", port), Page)  # this computer only
            break
        except OSError:
            continue
    else:
        raise SystemExit("Ports 8000 to 8009 are all in use. Close another server and try again.")

    address = f"http://127.0.0.1:{port}/"
    print(f"The cafeteria is open at {address}\nPress Ctrl+C to close it.", flush=True)
    webbrowser.open(address)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("The cafeteria is closed.")


if __name__ == "__main__":
    main()
