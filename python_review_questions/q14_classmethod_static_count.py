"""14. 类方法与静态方法

题目：统计创建的对象数量。
"""


class Person:
    count = 0

    def __init__(self):
        Person.count += 1

    @classmethod
    def total(cls):
        return cls.count


if __name__ == "__main__":
    p1 = Person()
    p2 = Person()
    print(Person.total())
