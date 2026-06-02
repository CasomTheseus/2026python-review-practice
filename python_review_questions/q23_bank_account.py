"""23. 模拟银行系统（封装 + 静态方法 + 异常处理）

题目：账户余额不能为负，否则抛出异常。
"""


class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

    @staticmethod
    def bank_name():
        return "Python Bank"


if __name__ == "__main__":
    acc = BankAccount(100)
    try:
        acc.withdraw(150)
    except ValueError as e:
        print(e)
