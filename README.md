# Rushmore_Pizza_app
Developing a CLI application in ording pizza for Rushmore Pizza
rushmore_pizza_v2 

---

# 🍕 RushMore Pizzeria Ordering System

This is a fun, interactive Python program that simulates a pizza shop ordering system — complete with a "Pizza of the Day" discount, bulk order discounts, and automatic order tracking in a JSON file.

Whether you're in the mood for a whole box or just a few slices, this script has you covered.

---

## ✨ Features

* **Interactive Menu** – Choose from a list of pizzas by typing their number.
* **Pizza of the Day** – Automatically picks a random pizza each time the program runs and gives an extra 25% discount.
* **Flexible Orders** – Order by the box or by the slice.
* **Bulk Discounts**:

  * 10% off for 5–9 boxes
  * 20% off for 10+ boxes
  * 5% off for 8+ slices
* **Receipt Display** – Shows order details and discounts applied.
* **Persistent Order History** – Saves all orders into a `pizza_orders.json` file.

---

## 🗂 File Structure

```
.
├── pizza_orders.json    # Stores all orders
├── pizzeria.py          # Main program file
└── README.md            # You are here
```

---

## 📦 Installation & Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/rushmore-pizzeria.git
   cd rushmore-pizzeria
   ```

2. **Run the script**

   ```bash
   python pizzeria.py
   ```

No external libraries are needed — it’s pure Python.

---

## 🛠 How It Works

1. **Start the program** – You’ll be greeted with the menu and see the day’s special pizza.
2. **Pick your pizza** – Enter the number of your choice (1–9).
3. **Choose box or slice** – You’ll then be asked to pick how you want your order.
4. **Get your receipt** – Your total, along with any discounts, will be shown.
5. **Order history** – Each order is saved into `pizza_orders.json` so you can keep track.

---

## 📝 Example Order Flow

```
================ Welcome to RushMore Pizzeria ================
*** Today's Pizza of the Day: Greek! Get 25% Off! ***

------------------ MENU ------------------
1: Classic - $3.4
2: Chicken - $4.5
...
------------------------------------------
Pick your choice from (1-9) or type 'q' to quit:
What do you want to pick? 3

You selected: Pepperoni
Price: $4.0 per box | $0.5 per slice
Select 'B' for Box or 'S' for Slice (or 'q' to cancel): B
How many Box(es) do you want? 6

=========== RECEIPT ===========
Pizza: Pepperoni
Quantity: 6 box(es)
Total: $21.60
Discount Applied: Yes (10%)
===============================
```

---

## 📂 Example `pizza_orders.json`

```json
[
    {
        "order_datetime": "2025-06-20-11:43:46",
        "pizza_type": "Classic",
        "order_type": "Box",
        "quantity": 5,
        "total_price": 15.3,
        "discount_applied": true
    }
]
```

---

## 🎯 Future Improvements

* Add toppings selection.
* Integrate a graphical user interface (GUI).
* Allow multiple pizzas in a single order.
* Add customer name tracking.

---

## 💡 Author

Developed by **Godwin .A. Ibiam** — A simple pizza ordering simulation for learning Python, file handling, and interactive console programming.

---

