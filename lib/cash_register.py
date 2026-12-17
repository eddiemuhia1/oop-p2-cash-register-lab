#!/usr/bin/env python3

class CashRegister:
    def __init__(self, discount=0):
        self._discount = 0
        self.discount = discount
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        self.total = round(self.total + (price * quantity), 2)
        self.items.extend([item] * quantity)
        self.previous_transactions.append({
            "item": item,
            "price": price,
            "quantity": quantity,
        })

    def apply_discount(self):
        if not self.previous_transactions or self.discount == 0:
            print("There is no discount to apply.")
            return self.total

        self.total = round(self.total * (1 - self.discount / 100), 2)
        display_total = int(self.total) if self.total == int(self.total) else self.total
        print(f"After the discount, the total comes to ${display_total}.")
        return self.total
   

    def void_last_transaction(self):
        if not self.previous_transactions:
            print("There are no transactions to void.")
            return self.total

        last_transaction = self.previous_transactions.pop()
        item = last_transaction["item"]
        price = last_transaction["price"]
        quantity = last_transaction["quantity"]

        self.total = round(max(0, self.total - (price * quantity)), 2)

        for _ in range(quantity):
            if item in self.items:
                last_index = len(self.items) - 1 - self.items[::-1].index(item)
                self.items.pop(last_index)

        return self.total