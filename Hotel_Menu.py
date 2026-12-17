
# Creating a menu dictionary
menu = {
    'pizza': 40,
    'pasta': 30,
    'burger': 60,
    'coffee': 20,
}

# Greeting the customer
print("Welcome to our hotel!")
print("pizza: rs 40 \npasta: rs 30 \nburger: rs 60 \ncoffee: rs 20")

order_total = 0

# First order
item_1 = input("Enter the name you want to ORDER: ")

if item_1 in menu:
    order_total += menu[item_1]
    print(f"{item_1} added to your order. Price: {menu[item_1]}")

else:
    print(f"Sorry, we don't have {item_1} on the menu.")

# Asking for another order
another_order = input("Do you want to order another item? (yes/no): ")

if another_order.lower() == 'yes':
    item_2 = input("Enter the name you want to ORDER: ")

    if item_2 in menu:
        order_total += menu[item_2]
        print(f"{item_2} added to your order. Price: {menu[item_2]}")
    else:
        print(f"Sorry, we don't have {item_2} on the menu.")

# Final bill
print(f"Your total order amount is: rs {order_total}")
