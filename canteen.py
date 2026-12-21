# ==========================================
#       COLLEGE CANTEEN MANAGEMENT SYSTEM
#       Course 1.1 - Programming Fundamentals
#       Unit II - Data Structures
# ==========================================

# Food items and their prices
food_items = ["Sandwich", "Burger", "Pizza", "Tea", "Coffee", "Samosa"]

food_prices = [40, 60, 120, 15, 25, 15]

# Empty list to store customer orders
orders = []

# Welcome message
print("\n==========================================")
print("       WELCOME TO COLLEGE CANTEEN")
print("==========================================")

# Main menu
while True:

    print("\n--------------- MAIN MENU ---------------")
    print("1. View Food Menu")
    print("2. Place Order")
    print("3. View Pending Orders")
    print("4. Process Next Order")
    print("5. Exit")
    print("-----------------------------------------")

    choice = input("Enter your choice: ")

    # Option 1: Display food menu
    if choice == "1":

        print("\n============= FOOD MENU =============")

        for i in range(len(food_items)):
            print(f"{i + 1}. {food_items[i]} - Rs.{food_prices[i]}")

        print("=====================================")

    # Option 2: Place an order
    elif choice == "2":

        print("\n============= PLACE ORDER =============")

        for i in range(len(food_items)):
            print(f"{i + 1}. {food_items[i]} - Rs.{food_prices[i]}")

        item = int(input("\nSelect food item number: "))

        if item >= 1 and item <= len(food_items):

            quantity = int(input("Enter quantity: "))

            if quantity > 0:

                # Getting selected food details
                selected_food = food_items[item - 1]
                price = food_prices[item - 1]

                # Calculating total amount
                total = price * quantity

                # Creating order details
                order_details = (
                    f"{selected_food} | "
                    f"Quantity: {quantity} | "
                    f"Total: Rs.{total}"
                )

                # Adding order to queue
                orders.append(order_details)

                print("\n========== ORDER CONFIRMED ==========")
                print(f"Food Item : {selected_food}")
                print(f"Quantity  : {quantity}")
                print(f"Price     : Rs.{price}")
                print(f"Total     : Rs.{total}")
                print("=====================================")

                print("Your order has been added to the queue.")

            else:
                print("\nPlease enter a valid quantity.")

        else:
            print("\nInvalid food item selection.")

    # Option 3: View pending orders
    elif choice == "3":

        print("\n========== PENDING ORDERS ==========")

        if len(orders) > 0:

            for i in range(len(orders)):
                print(f"Order {i + 1}: {orders[i]}")

        else:
            print("No pending orders.")

        print("====================================")

    # Option 4: Process the next order
    elif choice == "4":

        print("\n========== PROCESS ORDER ==========")

        if len(orders) > 0:

            completed_order = orders.pop(0)

            print("Order completed successfully!")
            print(f"Completed Order: {completed_order}")

            print("\nRemaining Orders:")

            if len(orders) > 0:

                for i in range(len(orders)):
                    print(f"Order {i + 1}: {orders[i]}")

            else:
                print("No pending orders.")

        else:
            print("No orders available to process.")

        print("===================================")

    # Option 5: Exit application
    elif choice == "5":

        print("\nThank you for visiting our canteen!")
        print("Have a nice day!")
        break

    # Invalid menu selection
    else:

        print("\nInvalid choice! Please select between 1 and 5.")
