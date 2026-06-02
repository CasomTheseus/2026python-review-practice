"""11. 自定义可迭代对象

题目：实现一个返回平方数的可迭代类。
"""


class Squares:
    def __init__(self, n):
        self.n = n

    def __iter__(self):
        self.i = 0
        return self

    def __next__(self):
        if self.i >= self.n:
            raise StopIteration
        val = self.i**2
        self.i += 1
        return val


if __name__ == "__main__":
    for x in Squares(5):
        print(x)
