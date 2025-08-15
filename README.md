# Rushmore_Pizza_app
Developing a CLI application in ording pizza for Rushmore Pizza
rushmore_pizza_v2 

Name: Godwin Ibiam
Date: June 20, 2025

---

Part 1: Feature Enhancements

1. Expanded Pizza Menu
- Two new pizzas were added to the menu:
  - Hawaiian Pizza – $7.00 (menu item 8)
  - Greek Pizza – $8.00 (menu item 9)
- These pizzas appear automatically in the menu when the program runs.

2. Improved Slice Order Logic
- A 5% discount is now automatically applied when a customer orders 8 or more slices.
- Customers are not allowed to order more than 16 slices. If they try, the program displays an error and re-prompts for a valid amount.

---

Part 2: Creative Feature – Pizza of the Day

Feature Description:
A special "Pizza of the Day" feature was implemented to boost engagement and sales. Each time the application runs, it selects one random pizza from the menu as the Pizza of the Day.

Benefit:
Customers receive a 25% discount when ordering this special pizza (either box or slices). This feature is designed to encourage repeat visits and add a fun, dynamic element to the user experience.

How It Works:
- The Pizza of the Day is prominently displayed at the top of the menu.
- If a customer orders that pizza, the discount is automatically applied.
- Discounts are combined intelligently (e.g., 25% for Pizza of the Day + 5% for 8+ slices if applicable).

---

How to Access the New Feature

Simply run the Python script (rushmore_pizza_v2.py).
The Pizza of the Day will be shown in the welcome message.
Order that pizza in any form (Box or Slice) to enjoy the discount!