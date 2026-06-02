"""4. 判断素数（函数 + 循环）

题目：编写函数判断一个整数是否为素数。
"""


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


if __name__ == "__main__":
    print(is_prime(17))
