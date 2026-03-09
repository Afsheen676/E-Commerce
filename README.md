# E-Commerce Cart System

## Course
Object Oriented Programming (OOP)

## Project Overview
This project implements an **online shopping cart** system using Python OOP principles.  
It allows adding products to a catalog, adding/removing items in a cart, computing subtotals, applying discounts, and generating a receipt.  

The system uses the **Strategy Pattern** for pricing, so discounts can change dynamically without modifying core cart logic.

---

## Features
- Add products to catalog
- Add/remove/update quantity in cart
- Compute cart subtotal
- Compute checkout total using PricingStrategy
- Generate receipt lines with discount information
- CLI menu for user interaction

---

## Business Rules
- Product price must be **> 0**
- Quantity must be **>= 1**
- Adding an existing SKU increases quantity
- Discount strategy can be swapped at runtime
- Receipt must show which strategy was applied

---

## OOP Concepts Used
- **Abstraction**: `PricingStrategy` ABC defines the pricing contract
- **Polymorphism**: different strategies implement `calculate()` differently
- **Composition**: `ShoppingCart` contains `CartItem` objects; `CartItem` contains a `Product`
- **Encapsulation**: cart’s `_items` dict is private
- **Open/Closed Principle**: new discount strategies can be added without changing ShoppingCart
- **Separation of concerns**: receipt formatting separated from cart calculation

---

## Project Structure
E-Commerce-Cart-System/
│
├── src/ # Business logic
│ └── cart.py # Classes: Product, CartItem, ShoppingCart, PricingStrategy
├── tests/ # Unit tests
│ └── test_cart.py
├── cli.py # Command-line interface
└── README.md # Documentation

---

## Running the CLI Program

Run the interactive shopping cart:

```bash
python cli.py
Menu Options:

Add Product to Catalog

Add Product to Cart

Remove Product from Cart

Apply Percentage Discount

View Cart

Checkout and Exit

Running Unit Tests

Unit tests cover:

Adding/removing products

Subtotal and total calculations

Percentage discount strategy

Invalid quantity/price handling

Receipt lines generation

Run all tests:

python -m unittest discover

Or run specific test file:

python -m unittest tests/test_cart.py
Example Usage

Add product: SKU1, Laptop, 1000

Add product to cart: SKU1, quantity 2

Apply 10% discount

View cart/checkout:

SKU1 | Laptop | 2 x 1000.00 = 2000.00
Subtotal: 2000.00
Discount Applied: 200.00
Total: 1800.00
Notes on Design

ShoppingCart: manages cart items and applies pricing strategies

CartItem: links product and quantity

Product: immutable product data

PricingStrategy: allows runtime swap of discounts without modifying cart

CLI: handles user input/output separately from business logic