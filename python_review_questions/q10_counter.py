"""10. 嵌套函数与作用域

题目：使用嵌套函数实现计数器。
"""


def counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


if __name__ == "__main__":
    c = counter()
    print(c(), c(), c())
