# Mini E-Commerce System

**Project Number:** PS No. 47  
**Project Name:** Mini E-Commerce System  
**Programming Language:** Python 3  
**Project Type:** Console-Based Application

---

## Student Details

- **ERP ID:** RU-26-02395
- **Section:** A2

## Project Description

The Mini E-Commerce System is a console-based shopping application developed using Python. This project provides basic e-commerce functionalities for both administrators and customers.

The admin can add, update, delete, and view products. Customers can browse products, add items to their shopping cart, view their cart, and checkout.

Product information is stored in a text file using file handling.

## Features

- Add new products.
- Update existing product details.
- Delete products.
- View all available products.
- Add products to the shopping cart.
- View shopping cart details.
- Checkout and calculate the total amount.
- Automatically reduce product stock after checkout.
- Validate product prices.
- Check product availability and stock.
- Store product data in a text file.

## Technologies Used

- Python 3
- Lists
- Dictionaries
- Functions
- File Handling
- CRUD Operations

## Project Files

| File Name | Description |
|---|---|
| `code.py` | Main Python source code |
| `products.txt` | Stores product information |
| `README.md` | Project documentation |

## How to Run the Project

1. Install Python 3.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run the following command:

```bash
python code.py
```

5. The Mini E-Commerce System menu will appear.

## Test Cases

| Test Case | Input / Scenario | Expected Result |
|---|---|---|
| TC-01 | Add Laptop, Price: 50000, Stock: 5 | Product added successfully |
| TC-02 | Add Pen, Price: 1, Stock: 0 | Product added and out-of-stock message displayed |
| TC-03 (A) | Add Mouse with Price: -500 | Invalid price message |
| TC-03 (B) | Add Product ID P999 to cart | Product P999 not found |
| TC-04 (A) | Add Laptop P101, Quantity: 2 | Cart amount: 100000 |
| TC-04 (B) | Checkout Laptop | Order total: 100000, Remaining stock: 3 |
| TC-04 (C) | Delete Product P101 | Product deleted successfully |

## Expected Outcomes

- The system successfully manages product information.
- Customers can add available products to their cart.
- The system prevents ordering more products than available stock.
- Product stock is updated after checkout.
- Invalid prices and product IDs are handled properly.
- Product information is maintained using file handling.

## Project Mentor

- **Mentored by:** Mr. Satyaprakash Sethy
- **GitHub:** [@SATYAPRAKASHSETHY](https://github.com/SATYAPRAKASHSETHY)
- **Role:** Python Mentor / Technical Guide

---

**Project:** Mini E-Commerce System  
**PS No.:** 47  
**Department:** School of Computer Science and Engineering  
**University:** Rungta International Skills University