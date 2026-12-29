# Customer Billing and Inventory Management System

## Project Description

This is a simple Python project developed to manage customer purchases and generate bills.

The program allows customers to purchase products from the available inventory. It checks product availability, validates the entered quantity, updates the stock, and generates a bill based on the purchased products.

It also calculates discounts based on the total purchase amount and adds 18% GST to generate the final payable amount.

## Features

- Stores product details such as product ID, name, category, price and stock.
- Accepts customer ID and customer name.
- Allows customers to select multiple products.
- Validates product IDs and purchase quantities.
- Checks whether sufficient stock is available.
- Automatically updates the inventory after a successful purchase.
- Calculates the amount for each purchased product.
- Identifies products with a price greater than ₹1,000.
- Applies discounts based on the total purchase amount.
- Calculates 18% GST.
- Generates a detailed customer bill with the final payable amount.

## Python Concepts Used

- **Dictionary:** To store product details and inventory information.
- **List:** To store the purchased product details.
- **Functions:** To calculate the amount of each product.
- **Lambda Functions:** To perform operations using anonymous functions.
- **map():** To calculate the total amount for each purchased product.
- **filter():** To identify products with a price greater than ₹1,000.
- **reduce():** To calculate the grand total of all purchased products.
- **Loops:** To accept multiple products and display their details.
- **Conditional Statements:** To validate customer purchases, check stock availability and calculate discounts.

## Discount Calculation

The discount is calculated based on the total purchase amount.

| Purchase Amount | Discount |
|---|---:|
| ₹10,000 and above | 15% |
| ₹5,000 to ₹9,999 | 10% |
| ₹1,000 to ₹4,999 | 5% |
| Below ₹1,000 | No Discount |

After applying the discount, 18% GST is added to calculate the final payable amount.

## How to Run the Project

**Step 1:** Clone the repository.

```bash
git clone YOUR_REPOSITORY_URL
```

**Step 2:** Open the project folder.

```bash
cd Customer-Billing-System
```

**Step 3:** Run the Python file.

```bash
python customer_billing.py
```

## Sample Output

The program displays:

- Customer ID and customer name.
- Purchased product names.
- Product prices and quantities.
- Individual product amounts.
- Total purchase amount.
- Applicable discount.
- GST amount.
- Final payable amount.

## Learning Outcome

Through this project, I practised Python data structures, functions, lambda expressions and functional programming concepts such as `map()`, `filter()` and `reduce()`.

I also learned how to apply these concepts to solve a practical problem involving customer purchases, inventory management and billing calculations.

## Author

Suhas D
