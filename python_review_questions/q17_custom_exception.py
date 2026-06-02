"""17. 自定义异常

题目：当输入年龄小于 0 时抛出异常。
"""


class AgeError(Exception):
    pass


def set_age(age):
    if age < 0:
        raise AgeError("Age cannot be negative")
    return age


if __name__ == "__main__":
    try:
        set_age(-5)
    except AgeError as e:
        print(e)
