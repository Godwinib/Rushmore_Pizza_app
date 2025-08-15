import json
from datetime import datetime
import os
import random

def display_banner():
    print(r"""
        _..._
     .-'_..._''.           _     _     _ _      
   .' .'      '.\         | |   (_)   | | |     
  / .'                       \  /   __| | |__   
 . '                         / /   / _` | '_ \  
 | |                        / /   | (_| | | | | 
 | |                       /_/     \__,_|_| |_| 
 . '                                             
  \ '.                   🍕  RUSHMORE PIZZERIA  🍕
   '. '.______                 Fresh & Hot!
     '.______ '.  
             )  ) 
            /  /   
           /  /     
          /  /       
         (  (        
          \  \       
           \  \      
            '--'     

    ================================================
    """)


# Expanded pizza data with new menu items
pizza_data = {
    "1": {"name": "Classic", "price": 3.4},
    "2": {"name": "Chicken", "price": 4.5},
    "3": {"name": "Pepperoni", "price": 4.0},
    "4": {"name": "Deluxe", "price": 6.0},
    "5": {"name": "Vegetable", "price": 4.0},
    "6": {"name": "Chocolate", "price": 12.0},
    "7": {"name": "Cheese", "price": 5.0},
    "8": {"name": "Hawaiian", "price": 7.0},
    "9": {"name": "Greek", "price": 8.0}
}

ORDERDB_FILE = 'pizza_orders.json' # database file name

# Select a random pizza for Pizza of the Day special discount
pizza_of_the_day_key = random.choice(list(pizza_data.keys()))
pizza_of_the_day_name = pizza_data[pizza_of_the_day_key]['name']

def save_order_to_json(pizza_type, order_type, quantity, price, discount):
    order = {
        'order_datetime': datetime.now().strftime('%Y-%m-%d-%H:%M:%S'),
        'pizza_type': pizza_type,
        'order_type': order_type,
        'quantity': quantity,
        'total_price': price,
        'discount_applied': discount
    }

    if os.path.exists(ORDERDB_FILE):
        with open(ORDERDB_FILE, 'r+', encoding='utf-8') as file:
            try:
                data = json.load(file)
            except json.JSONDecodeError:
                data = []
            data.append(order)
            file.seek(0) # moves the cursor to the beginning of the file
            json.dump(data, file, indent=4)
    else:
        with open(ORDERDB_FILE, 'w', encoding='utf-8') as file:
            json.dump([order], file, indent=4)

def calculate_payment(price, quantity, discount_rate=0.0):
    total = price * quantity
    discount = total * discount_rate
    return total - discount

def handle_box_order(pizza_name, price):
    while True:
        qty_input = input("How many Box(es) do you want? (or type 'q' to cancel): ").strip()
        if qty_input.lower() == 'q':
            print('Box Order Cancelled')
            return
        elif qty_input.isdigit():
            quantity = int(qty_input)
            break
        else:
            print("Please enter a valid number.")

    # discount and payment
    discount_rate = 0.0
    if 5 <= quantity < 10:
        discount_rate = 0.10
    elif quantity >= 10:
        discount_rate = 0.20

    if pizza_name == pizza_of_the_day_name:
        discount_rate += 0.25
        print("\n*** Pizza of the Day Special! You get 25% off! ***")

    discount_applied = discount_rate > 0.0
    total = calculate_payment(price=price, quantity=quantity, discount_rate=discount_rate) # to cal the total
    print("\n=========== RECEIPT ===========")
    print(f"Pizza: {pizza_name}\nQuantity: {quantity} box(es)\nTotal: ${total:.2f}")
    if discount_applied:
        print(f"Discount Applied: Yes ({int(discount_rate * 100)}%)")
    print("===============================\n")

    save_order_to_json(pizza_type=pizza_name, order_type='Box', quantity=quantity, price=total, discount=discount_applied)

def handle_slice_order(pizza_name, slice_price):
    """
    Process slice order quantity and payments
    """
    while True:
        qty_input = input("How many slices do you want? (or type 'q' to cancel): ").strip()
        if qty_input.lower() == 'q':
            print('Slice Order Cancelled')
            return
        elif qty_input.isdigit():
            quantity = int(qty_input)
            if quantity > 16:
                print("Maximum of 16 slices per order. Please try again.")
                continue
            break
        else:
            print("Please enter a valid number.")

    discount_rate = 0.0
    if quantity >= 8:
        discount_rate = 0.05
        print("\n*** Slice Discount Applied! You get 5% off for ordering 8+ slices. ***")

    if pizza_name == pizza_of_the_day_name:
        discount_rate += 0.25
        print("*** Pizza of the Day Special! You get an additional 25% off! ***")

    discount_applied = discount_rate > 0.0
    total = calculate_payment(price=slice_price, quantity=quantity, discount_rate=discount_rate)
    print("\n=========== RECEIPT ===========")
    print(f"Pizza: {pizza_name}\nQuantity: {quantity} slice(s)\nTotal: ${total:.2f}")
    if discount_applied:
        print(f"Discount Applied: Yes ({int(discount_rate * 100)}%)")
    print("===============================\n")
# save to the database
    save_order_to_json(pizza_type=pizza_name, order_type='Slice', quantity=quantity, price=total, discount=discount_applied)

def pizza_selection_order(pizza_type):
    """
    Handling Pizza Type Based on Boxes or Slices
    """
    if pizza_type in pizza_data:
        pizza = pizza_data[pizza_type]
        name = pizza["name"]
        price = pizza['price'] # per box
        slice_price = round(price / 8, 2)

        print(f"\nYou selected: {name}")
        print(f"Price: ${price} per box | ${slice_price} per slice")
        # select either box or slices
        while True:
            choice = input("Select 'B' for Box or 'S' for Slice (or 'q' to cancel): ").strip().upper()
            if choice == 'B':
                handle_box_order(pizza_name=name, price=price)
                break
            elif choice == 'S':
                handle_slice_order(pizza_name=name, slice_price=slice_price)
                break
            elif choice == 'Q':
                print("Order Cancelled!")
                break
            else:
                print("Select either B, S or q")
    else:
        print("We do not have this Pizza Flavour for now.")
    # main pizza order system
def main_system():
    display_banner()
    print(f"*** Today's Pizza of the Day: {pizza_of_the_day_name}! Get 25% Off! ***\n")
    ...
    while True:
        print("------------------ MENU ------------------")
        # display menu
        for key, value in pizza_data.items():
            print(f"{key}: {value['name']} - ${value['price']}")
        print("------------------------------------------")

        print("Pick your choice from (1-9) or type 'q' to quit:")
        # make a selection
        choice = input("What do you want to pick? ").strip().lower()
        if choice == 'q':
            print("\nGoodbye and Have a nice day! Come back another time...")
            break
        elif choice in pizza_data:
            pizza_selection_order(choice)
        else:
            print("Invalid Input, Please Try Again!")

if __name__ == "__main__":
    main_system()
