"""16. 装饰器示例

题目：编写一个计时装饰器。
"""

import time


def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        res = func(*args, **kwargs)
        print("Time:", time.time() - start)
        return res

    return wrapper


@timer
def slow():
    time.sleep(1)


if __name__ == "__main__":
    slow()
