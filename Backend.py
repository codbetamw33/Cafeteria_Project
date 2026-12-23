import time
# Menu for the cafeteria

menu = {
    "Breakfast": ["Pancakes", "Eggs", "Cereal", "Bacon & Eggs"],
    "Lunch": ["Pizza", "Burger", "Salad"],
    "Dinner": ["Steak", "Pasta", "Fish & Chips"],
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
    "Fish & Chips": 34.99
}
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
def customize(item, extras):
    item_name = item
    customization_price = 0

    answer = input(f"Would you like to customize your {item}? (yes/no) ")

    if answer == "yes":
        number = 1
        options = []

        for extra, price in extras.items():
            print(f"{number}. {extra} (+{price} SAR)")
            options.append(extra)
            number += 1

        try:
            selection = int(input("Choose an extra: "))

            if 1 <= selection <= len(options):
                selected_extra = options[selection - 1]
                customization_price = extras[selected_extra]
                item_name += " + " + selected_extra
            else:
                print("Invalid option.")
        except ValueError:
            print("Please enter a number.")

    return item_name, customization_price

print("\nHere are the prices for our menu items:")
for item, price in Prices.items():
    print(f"{item}: {price:.2f} SAR")

# Choices
Tax = 0.15
ordering = "yes"
while ordering == "yes":
    choice = input("What would you like to order? ")
    customization_price = 0
    item_name = choice
    if choice == "Burger":
        item_name, customization_price = customize("Burger", BurgerExtras)
    elif choice == "Pizza":
        item_name, customization_price = customize("Pizza", PizzaExtras)
   
    try:
        quantity = int(input(f"How many {choice}s would you like to order? "))
    except ValueError:
        print("Please enter a valid quantity (a number greater than 0).")
        continue
    if choice in Prices and quantity > 0: 
        item_price = Prices[choice] + customization_price
        price_without_tax = item_price * quantity

        print(f"The total price for {quantity} {choice}(s) is: {price_without_tax:.2f} SAR (they've been added to your cart)")
        cart.append([item_name, quantity, price_without_tax])
    elif quantity <= 0 and choice not in Prices:
        print("Please enter a valid quantity greater than 0 and a valid menu item. (maybe you misspelled it?)")
    elif quantity <= 0:
        print("Please enter a valid quantity greater than 0.")
    else:
        print(f"Sorry, we don't have {choice} on the menu. (maybe you misspelled it?)")

    

    ordering = input("Would you like to order anything else? (yes/no) ")

remove = input("Would you like to remove any items from your cart? (yes/no) ")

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
    if cart[index][1] > 1:
        unit_price = cart[index][2] / cart[index][1]
        cart[index][1] -= 1
        cart[index][2] -= unit_price
        remove = input("Would you like to remove any more items from your cart? (yes/no) ")
    else:
     cart.pop(index)



# receipt

print("===============================================")
print("\nRECEIPT:")
print("===============================================")
print("Item\tQuantity\tPrice")
for item, quantity, price in cart:
    print(f"{item}\tx{quantity}\t{price:.2f} SAR")
print("------------------------------------------------")
total_price = sum(price for _, _, price in cart)
tax_amount = total_price * Tax
print(f"Subtotal\t\t{total_price:.2f} SAR \nTax (15%)\t\t{tax_amount:.2f} SAR \nTotal\t\t\t{total_price + tax_amount:.2f} SAR")
print("===============================================")


# payment

paid = False
final_total = round(total_price + tax_amount, 2)

while not paid and len(cart) > 0:
    
    payment = input("Please choose your payment method (cash/card): ")
    
    
    if payment == "cash":
        try:
            cash = float(input("Enter the cash amount: "))
        except ValueError:
            print("Please enter a valid number.")
            continue
    
        if cash >= final_total:
            change = cash - final_total
            print(f"Payment successful you change is {change:.2f} SAR")
            paid = True
        else:
            print("insufficient cash, broke boy")
    elif payment == "card":
            print("Processing card payment...")
            time.sleep(2)   
            print("Payment successful!")
            paid = True

    else:
            print("Invalid payment method. Please choose either 'cash' or 'card'.")

paid = True