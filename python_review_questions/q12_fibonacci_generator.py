"""12. 生成器函数

题目：使用生成器生成斐波那契数列。
"""


def fib(n):
    a, b = 0, 1
    while a < n:
        yield a
        a, b = b, a + b


if __name__ == "__main__":
    print(list(fib(100)))
