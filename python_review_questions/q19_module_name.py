"""19. 模块导入与 __name__

题目：编写模块并在主程序中调用。
"""


def add(a, b):
    return a + b


if __name__ == "__main__":
    print(add(1, 2))
    print(add(3, 4))
