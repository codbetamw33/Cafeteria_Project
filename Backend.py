
# Menu for the cafeteria

menu = {
    "Breakfast": ["Pancakes", "Eggs", "Cereal", "Bacon & Eggs"],
    "Lunch": ["Pizza", "Burger", "Salad"],
    "Dinner": ["Steak", "Pasta", "Fish & Chips"],
}
# Cart
cart = []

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



print("\nHere are the prices for our menu items:")
for item, price in Prices.items():
    print(f"{item}: {price:.2f} SAR")

# Choices

ordering = "yes"
while ordering == "yes":
    choice = input("What would you like to order? ")
    try:
        quantity = int(input(f"How many {choice}s would you like to order? "))
    except ValueError:
        print("Please enter a valid quantity (a number greater than 0).")
        continue
    Tax = 0.15
    if choice in Prices and quantity > 0: 
        item_price = Prices[choice]
        price_without_tax = item_price * quantity

        print(f"The total price for {quantity} {choice}(s) is: {price_without_tax:.2f} SAR (they've been added to your cart)")
        cart.append((choice, quantity, price_without_tax))
    elif quantity <= 0 and choice not in Prices:
        print("Please enter a valid quantity greater than 0 and a valid menu item. (maybe you misspelled it?)")
    elif quantity <= 0:
        print("Please enter a valid quantity greater than 0.")
    else:
        print(f"Sorry, we don't have {choice} on the menu. (maybe you misspelled it?)")

    

    ordering = input("Would you like to order anything else? (yes/no) ")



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