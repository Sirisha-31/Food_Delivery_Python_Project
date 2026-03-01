# ----------------------------------------
# Food Delivery System (Final Version)
# ----------------------------------------

menu = {
    "Burger": 100,
    "Pizza": 200,
    "Biryani": 150
}

users = {}
cart = {}
order_history = []

# ----------------------------------------
# FILE HANDLING
# ----------------------------------------

def load_users():
    try:
        with open("users.txt", "r") as file:
            for line in file:
                username, password = line.strip().split(",")
                users[username] = password
    except FileNotFoundError:
        pass

def save_users():
    with open("users.txt", "w") as file:
        for username, password in users.items():
            file.write(username + "," + password + "\n")

def load_orders():
    try:
        with open("orders.txt", "r") as file:
            for line in file:
                order = eval(line.strip())
                order_history.append(order)
    except FileNotFoundError:
        pass

def save_orders():
    with open("orders.txt", "w") as file:
        for order in order_history:
            file.write(str(order) + "\n")

# ----------------------------------------
# USER SYSTEM
# ----------------------------------------

def register():
    username = input("Enter new username: ").strip()

    if username in users:
        print("Username already exists!")
    else:
        password = input("Enter password: ").strip()
        users[username] = password
        save_users()
        print("Registration successful!")

def login():
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    if username in users and users[username] == password:
        print("Login successful!")
        return True
    else:
        print("Invalid username or password!")
        return False

# ----------------------------------------
# FOOD SYSTEM
# ----------------------------------------

def view_menu():
    print("\n--- MENU ---")
    for item, price in menu.items():
        print(item, ":", price)

def add_to_cart():
    item_name = input("Enter item name: ").strip()

    if item_name in menu:
        try:
            quantity = int(input("Enter quantity: "))
            if quantity <= 0:
                print("Invalid quantity!")
                return
        except ValueError:
            print("Enter valid number!")
            return

        if item_name in cart:
            cart[item_name] += quantity
        else:
            cart[item_name] = quantity

        print("Item added successfully!")
    else:
        print("Item not available!")

def view_cart():
    print("\n--- CART ---")
    total = 0

    if not cart:
        print("Cart is empty!")
        return

    for item, quantity in cart.items():
        price = menu[item]
        item_total = price * quantity
        total += item_total
        print(item, "x", quantity, "=", item_total)

    print("Total Amount =", total)

def remove_item():
    item_name = input("Enter item name to remove: ").strip()

    if item_name in cart:
        del cart[item_name]
        print("Item removed successfully!")
    else:
        print("Item not in cart!")

def place_order():
    if not cart:
        print("Cart is empty! Cannot place order.")
        return

    order_history.append(cart.copy())
    save_orders()
    cart.clear()
    print("Order placed successfully!")

def view_order_history():
    print("\n--- ORDER HISTORY ---")

    if not order_history:
        print("No orders placed yet!")
        return

    order_number = 1
    for order in order_history:
        print("\nOrder", order_number)
        total = 0

        for item, quantity in order.items():
            price = menu[item]
            item_total = price * quantity
            total += item_total
            print(item, "x", quantity, "=", item_total)

        print("Total =", total)
        order_number += 1

# ----------------------------------------
# ADMIN PANEL
# ----------------------------------------

def admin_panel():
    password = input("Enter admin password: ").strip()

    if password != "admin123":
        print("Wrong password!")
        return

    item = input("Enter new food item name: ").strip()

    try:
        price = int(input("Enter price: "))
    except ValueError:
        print("Invalid price!")
        return

    menu[item] = price
    print("New item added successfully!")

# ----------------------------------------
# PROGRAM START
# ----------------------------------------

load_users()
load_orders()

# LOGIN LOOP
while True:
    print("\n===== Welcome =====")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        register()

    elif choice == "2":
        if login():
            break

    elif choice == "3":
        exit()

    else:
        print("Invalid choice!")

# MAIN LOOP
while True:
    print("\n===== Food Delivery System =====")
    print("1. View Menu")
    print("2. Add to Cart")
    print("3. View Cart")
    print("4. Remove Item")
    print("5. Place Order")
    print("6. View Order History")
    print("7. Admin Panel")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        view_menu()
    elif choice == "2":
        add_to_cart()
    elif choice == "3":
        view_cart()
    elif choice == "4":
        remove_item()
    elif choice == "5":
        place_order()
    elif choice == "6":
        view_order_history()
    elif choice == "7":
        admin_panel()
    elif choice == "8":
        print("Thank you for using our system!")
        break
    else:
        print("Invalid choice!")