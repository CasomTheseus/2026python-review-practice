"""8. 带默认参数和可变参数的函数

题目：计算任意数量数字的平均值，支持默认权重。
"""


def average(*args, weight=1):
    return sum(args) * weight / len(args)


if __name__ == "__main__":
    print(average(80, 90, 100))
    print(average(80, 90, 100, weight=2))
