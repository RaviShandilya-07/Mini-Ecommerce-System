
# Test Cases – Mini E-Commerce System

**PS No.:** 47  
**Project Title:** Mini E-Commerce System  
**Language:** Python 3  
**Concepts:** Products, Cart, CRUD, File Handling

## Problem Statement

Create a console shopping application where an admin adds, updates and deletes products and a customer adds products to a cart and checks out. Product data is stored in a file.

**Note:** Products are stored in products.txt (ID, name, price, stock). The first product ID is P101. Checkout reduces the stock. Each test case starts with an empty product list unless stated.

## Test Cases (4 Cases)

### Test Case 1: Normal Input

**Input:**
- Menu option 1 (Add product)
- Product Name: Laptop
- Price: 50000
- Stock: 5

**Expected Output:**
```text
Product added.
ID: P101 | Laptop | Price: 50000 | Stock: 5
```

### Test Case 2: Boundary / Minimum Input

**Input:**
- Menu option 1 (Add product)
- Product Name: Pen
- Price: 1 (minimum)
- Stock: 0

**Expected Output:**
```text
Product added.
ID: P101 | Pen | Price: 1 | Stock: 0
Warning: Pen is out of stock.
```

### Test Case 3: Invalid Input

**Input:**

(a) Add product:
- Name: Mouse
- Price: -500

(b) Add to cart:
- Product ID: P999

**Expected Output:**
```text
(a) Invalid price. Price must be a positive number.
(b) Product P999 not found.
```

### Test Case 4: Different Valid Scenario

**Initial Product:**
```text
Product ID: P101
Name: Laptop
Price: 50000
Stock: 5
```

**Input:**

(a) Add to cart:
- Product ID: P101
- Quantity: 2

(b) Checkout

(c) Delete product P101

**Expected Output:**
```text
(a) Laptop x2 added | Amount: 100000

(b) Order total: 100000
    Laptop stock left: 3

(c) Product 'Laptop' deleted.
    Products left: 0
```

## Bare Minimum Requirements

1. Write the solution in Python 3 (one .py file) and run it from the console.
2. Store the products in a list of dictionaries and the cart in a dictionary.
3. Write functions for add, update, delete, view, add to cart and checkout (CRUD).
4. Reduce the stock at checkout and do not allow ordering more than the stock available.
5. Load the products from the file at start and save them after every change.
