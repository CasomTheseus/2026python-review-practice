"""25. 商品库存系统（OOP + 字典 + 异常处理）

题目：使用字典存储商品库存，出库时检查库存是否充足。
"""


class Inventory:
    def __init__(self):
        self.items = {}

    def add(self, name, qty):
        self.items[name] = self.items.get(name, 0) + qty

    def remove(self, name, qty):
        if self.items.get(name, 0) < qty:
            raise ValueError("Not enough stock")
        self.items[name] -= qty


if __name__ == "__main__":
    inv = Inventory()
    inv.add("apple", 10)
    inv.remove("apple", 5)
    print(inv.items)
