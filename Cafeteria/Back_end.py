# الكود من ناصرالعتيبي و حسان العماري
import time
import math
# Menu for the cafeteria

menu = {
    "Breakfast": ["Pancakes", "Eggs", "Cereal", "Bacon & Eggs"],
    "Lunch": ["Pizza", "Burger", "Salad"],
    "Dinner": ["Steak", "Pasta", "Fish & Chips"],
    "Sides": ["Fries", "Nuggets"],
    "Drinks": ["Water", "Soda"]
 }

# Cart
cart = []
def display_cart():
    if len(cart) == 0:
        print("\nYour cart is empty!")
    else:
        print("\nYour cart:")
    number = 1
    for item, quantity, price in cart:
        print(f"{number}. {item} x{quantity} - {price:.2f} SAR")
        number += 1

print("================================================")
print("Welcome to the cafeteria! Here is our menu:")
print("===============================================")
print("Breakfast:", ", " .join(menu["Breakfast"]))
print("===============================================")
print("Lunch:", ", " .join(menu["Lunch"]))
print("===============================================")
print("Dinner:", ", " .join(menu["Dinner"]))
print("===============================================")
print("Sides:", ", " .join(menu["Sides"]))
print("===============================================")
print("Drinks:", ", " .join(menu["Drinks"]))
print("===============================================")

# Prices
Prices = {
    "Pancakes": 12.99,
    "Eggs": 6.99,
    "Cereal": 7.99,
    "Bacon & Eggs": 15.99,
    "Pizza": 30.99,
    "Burger": 12.99,
    "Salad": 8.99,
    "Steak": 40.99,
    "Pasta": 30.99,
    "Fish & Chips": 34.99,
    "Fries": 7.99,
    "Nuggets": 8.99,
    "Water": 2.99,
    "Soda": 5.99
}
GOLD_BURGER = "Godly Burger of Gold"
KONAMI = "↑↑↓↓←→←→BA"


def unlock_gold(code):
    """Accept the arrow string or a sequence of browser key names."""
    if isinstance(code, list) and all(isinstance(key, str) for key in code):
        code = " ".join(code)
    if not isinstance(code, str):
        return False
    arrows = {"UP": "↑", "DOWN": "↓", "LEFT": "←", "RIGHT": "→"}
    keys = [key.removeprefix("ARROW") for key in code.upper().split()]
    if "".join(arrows.get(key, key) for key in keys) != KONAMI:
        return False
    if GOLD_BURGER not in Prices:
        Prices[GOLD_BURGER] = 6767.67
        menu["Lunch"].append(GOLD_BURGER)
    return True


BurgerExtras = {
    "Cheese": 2,
    "Bacon": 3,
    "Extra Sauce": 1
}

PizzaExtras = {
    "Extra Cheese": 3,
    "Pepperoni": 5,
    "Mushrooms": 3
}

# Functions

# CUSTOMIZATION FUNCTION

def customize(item, extras):
    item_name = item
    customization_price = 0

    answer = input(f"Would you like to customize your {item}? (yes/no) ").strip().lower()
    while answer != "yes" and answer != "no":
        print("Please only type yes or no.")
        answer = input(f"Would you like to customize your {item}? (yes/no) ").strip().lower()
    if answer == "yes":
        number = 1
        options = []

        for extra, price in extras.items():
            print(f"{number}. {extra} (+{price} SAR)")
            options.append(extra)
            number += 1

        while True:
            try:
                selection = int(input("Choose an extra: "))

                if 1 <= selection <= len(options):
                    selected_extra = options[selection - 1]
                    customization_price = extras[selected_extra]
                    item_name += " + " + selected_extra
                    break
                else:
                    print("Invalid option. Try again.")

            except ValueError:
                print("Please enter a valid number.")

    return item_name, customization_price

# CALCULATION FUNCTION

def calculate_total(cart, tax_rate):
    subtotal = sum(price for _, _, price in cart)
    tax_amount = subtotal * tax_rate
    final_total = round(subtotal + tax_amount, 2)

    return subtotal, tax_amount, final_total

# ADD TO CART FUNCTION

def add_to_cart(cart, item_name, quantity, item_price):
    price_without_tax = item_price * quantity
    cart.append([item_name, quantity, price_without_tax])
    return price_without_tax

# REMOVAL FUNCTION

def remove_from_cart(cart, index):
    if cart[index][1] > 1:
        unit_price = cart[index][2] / cart[index][1]
        cart[index][1] -= 1
        cart[index][2] -= unit_price
    else:
        cart.pop(index)

# RECEIPT FUNCTION

def display_receipt(cart, subtotal, tax_amount, final_total):
    print("===============================================")
    print("                  RECEIPT")
    print("===============================================")
    print("Item\tQuantity\tPrice")

    for item, quantity, price in cart:
        print(f"{item}\tx{quantity}\t{price:.2f} SAR")

    print("-----------------------------------------------")
    print(f"Subtotal: {subtotal:.2f} SAR")
    print(f"Tax (15%): {tax_amount:.2f} SAR")
    print(f"Total: {final_total:.2f} SAR")
    print("===============================================")

# CHECKOUT FUNCTION

def checkout(final_total):
    paid = False

    while not paid:
        payment = input("Choose payment method (cash/card): ").strip().lower()

        if payment == "cash":
            try:
                cash = float(input("Enter the cash amount: "))
            except ValueError:
                print("Please enter a valid number.")
                continue
            if not math.isfinite(cash):
                print("bro thats cheating wtf")
                continue
            if cash >= final_total:
                change = cash - final_total
                print(f"Payment successful! Your change is {change:.2f} SAR")
                paid = True
            else:
                print("Insufficient cash, broke boy.")

        if payment == "card":
            print("Processing card payment...")
            time.sleep(2)
            print("Payment successful!")
            paid = True

        else:
            print("Invalid payment method.")


# Display prices
print("\nHere are the prices for our menu items:")
for item, price in Prices.items():
    print(f"{item}: {price:.2f} SAR")

# Choices
Tax = 0.15
ordering = "yes"
while ordering == "yes":
    choice = input("What would you like to order? ").strip().title()
    if unlock_gold(choice):
        print(f"Secret lunch unlocked! {GOLD_BURGER} — {Prices[GOLD_BURGER]:.2f} SAR")
        continue
    if choice == GOLD_BURGER.title():
        choice = GOLD_BURGER
    customization_price = 0
    item_name = choice
    if choice == "Burger":
        item_name, customization_price = customize("Burger", BurgerExtras)
    elif choice == "Pizza":
        item_name, customization_price = customize("Pizza", PizzaExtras)

    quantity_input = input(f"How many {choice}s would you like to order? ")
    while quantity_input == "no":
        print("FYM NO???")
        quantity_input = input("PLEASE put an actual number now: ")
        continue
    
    try:
        quantity = int(quantity_input)
        if quantity == 67:
            print("\nwow youre so funny...")
    except ValueError:
        quantity = 0
    if choice in Prices and quantity > 0:
        item_price = Prices[choice] + customization_price
        price_without_tax = add_to_cart(cart, item_name, quantity, item_price)

        print(f"Added {quantity} {item_name}(s) for {price_without_tax:.2f} SAR")
    elif quantity <= 0 and choice not in Prices:
        print("Please enter a valid quantity greater than 0 and a valid menu item. (maybe you misspelled it?)")
    elif quantity <= 0:
        print("Please enter a valid quantity greater than 0.")
    else:
        print(f"Sorry, we don't have {choice} on the menu. (maybe you misspelled it?)")

    

    ordering = input("Would you like to order anything else? (yes/no) ").strip().lower()

    while ordering != "yes" and ordering != "no":
          
          print("Please only type yes or no.")
          ordering = input("Would you like to order anything else? (yes/no) ").strip().lower()

remove = input("Would you like to remove any items from your cart? (yes/no) ").strip().lower()

while remove != "yes" and remove != "no":
            
            print("Please only type yes or no.")
            remove = input("Would you like to remove another item? (yes/no) ").strip().lower()

while remove == "yes" and len(cart) > 0:
    display_cart()
    try:
        item_to_remove = int(input("Enter the item number: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if item_to_remove < 1 or item_to_remove > len(cart):
        print("That item doesn't exist in your cart.")
        continue
    index = item_to_remove - 1
    remove_from_cart(cart, index)
    display_cart()

    if len(cart) > 0:
        remove = input("Would you like to remove another item? (yes/no) ").strip().lower()

        while remove != "yes" and remove != "no":

            print("Please only type yes or no.")
            remove = input("Would you like to remove another item? (yes/no) ").strip().lower()




# receipt

subtotal, tax_amount, final_total = calculate_total(cart, Tax)
display_receipt(cart, subtotal, tax_amount, final_total)

# payment

if len(cart) > 0:
    checkout(final_total)
