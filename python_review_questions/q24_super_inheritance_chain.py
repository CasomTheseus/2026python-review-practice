"""24. 使用 super() 的多层继承结构

题目：构建“员工 → 管理者 → CEO”继承链，并正确使用 super()。
"""


class Employee:
    def work(self):
        return "Working"


class Manager(Employee):
    def work(self):
        return super().work() + " as manager"


class CEO(Manager):
    def work(self):
        return super().work() + " and making decisions"


if __name__ == "__main__":
    print(CEO().work())
