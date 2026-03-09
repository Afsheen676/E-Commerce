from __future__ import annotations
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict


# ===== Pricing Strategy =====
class PricingStrategy(ABC):
    @abstractmethod
    def calculate(self, subtotal: float) -> float:
        pass


class NoDiscount(PricingStrategy):
    def calculate(self, subtotal: float) -> float:
        return subtotal


class PercentageDiscount(PricingStrategy):
    def __init__(self, percent: float):
        if not (0 <= percent <= 100):
            raise ValueError("Percent must be between 0 and 100.")
        self.percent = percent

    def calculate(self, subtotal: float) -> float:
        return subtotal * (1 - self.percent / 100)


# ===== Data Models =====
@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: float


@dataclass
class CartItem: 
    product: Product
    qty: int = 1

    def subtotal(self) -> float:
        return self.product.price * self.qty


# ===== Shopping Cart =====
class ShoppingCart:
    def __init__(self, strategy: PricingStrategy):
        self._items: Dict[str, CartItem] = {}
        self.strategy = strategy

    def add(self, product: Product, qty: int = 1) -> None:
        if qty < 1:
            raise ValueError("Quantity must be >= 1.")
        if product.price <= 0:
            raise ValueError("Product price must be > 0.")
        if product.sku in self._items:
            self._items[product.sku].qty += qty
        else:
            self._items[product.sku] = CartItem(product, qty)

    def remove(self, sku: str) -> None:
        if sku not in self._items:
            raise KeyError(f"Product {sku} not in cart.")
        del self._items[sku]

    def subtotal(self) -> float:
        return sum(item.subtotal() for item in self._items.values())

    def total(self) -> float:
        return self.strategy.calculate(self.subtotal())

    def receipt_lines(self) -> list[str]:
        lines = []
        for item in self._items.values():
            lines.append(
                f"{item.product.sku} | {item.product.name} | {item.qty} x {item.product.price:.2f} = {item.subtotal():.2f}"
            )
        lines.append(f"Subtotal: {self.subtotal():.2f}")
        discount = self.subtotal() - self.total()
        lines.append(f"Discount Applied: {discount:.2f}")
        lines.append(f"Total: {self.total():.2f}")
        return lines
    from src.cart import ShoppingCart, Product, NoDiscount, PercentageDiscount

def main():
    print("=== E-Commerce Shopping Cart ===")
    cart = ShoppingCart(NoDiscount())

    catalog = {}  # sku -> Product

    while True:
        print("\nMenu:")
        print("1. Add Product to Catalog")
        print("2. Add Product to Cart")
        print("3. Remove Product from Cart")
        print("4. Apply Percentage Discount")
        print("5. View Cart")
        print("6. Checkout and Exit")
        choice = input("Enter choice: ")

        try:
            if choice == "1":
                sku = input("SKU: ")
                name = input("Name: ")
                price = float(input("Price: "))
                if price <= 0:
                    print("Price must be positive.")
                    continue
                catalog[sku] = Product(sku, name, price)
                print("Product added to catalog.")

            elif choice == "2":
                sku = input("SKU to add to cart: ")
                if sku not in catalog:
                    print("Product not in catalog.")
                    continue
                qty = int(input("Quantity: "))
                cart.add(catalog[sku], qty)
                print("Product added to cart.")

            elif choice == "3":
                sku = input("SKU to remove from cart: ")
                cart.remove(sku)
                print("Product removed from cart.")

            elif choice == "4":
                percent = float(input("Discount percent (0-100): "))
                cart.strategy = PercentageDiscount(percent)
                print(f"Percentage discount of {percent}% applied.")

            elif choice == "5":
                print("\nCart:")
                for line in cart.receipt_lines():
                    print(line)

            elif choice == "6":
                print("\nFinal Receipt:")
                for line in cart.receipt_lines():
                    print(line)
                print("Thank you for shopping!")
                break

            else:
                print("Invalid choice.")

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
    import unittest
from src.cart import Product, ShoppingCart, NoDiscount, PercentageDiscount, CartItem

class TestShoppingCart(unittest.TestCase):
    def setUp(self):
        self.p1 = Product("SKU1", "Laptop", 1000)
        self.p2 = Product("SKU2", "Mouse", 50)
        self.cart = ShoppingCart(NoDiscount())

    def test_add_and_subtotal(self):
        self.cart.add(self.p1, 2)
        self.cart.add(self.p2, 1)
        self.assertEqual(self.cart.subtotal(), 2050)

    def test_add_increases_qty(self):
        self.cart.add(self.p1, 1)
        self.cart.add(self.p1, 2)
        self.assertEqual(self.cart._items["SKU1"].qty, 3)

    def test_remove_item(self):
        self.cart.add(self.p1, 1)
        self.cart.remove("SKU1")
        self.assertEqual(len(self.cart._items), 0)

    def test_invalid_qty_price(self):
        with self.assertRaises(ValueError):
            self.cart.add(self.p1, 0)
        p_invalid = Product("SKU3", "Invalid", 0)
        with self.assertRaises(ValueError):
            self.cart.add(p_invalid, 1)

    def test_no_discount_total(self):
        self.cart.add(self.p1, 1)
        self.assertEqual(self.cart.total(), 1000)

    def test_percentage_discount(self):
        self.cart.add(self.p1, 2)
        self.cart.strategy = PercentageDiscount(10)
        self.assertEqual(self.cart.total(), 1800)

    def test_receipt_lines(self):
        self.cart.add(self.p1, 1)
        self.cart.strategy = PercentageDiscount(10)
        lines = self.cart.receipt_lines()
        self.assertIn("Discount Applied: 100.00", lines[-2])
        self.assertIn("Total: 900.00", lines[-1])

if __name__ == "__main__":
    unittest.main()