"""6. 字符串编码与解码

题目：将字符串编码为 UTF-8，再解码回 Unicode。
"""


if __name__ == "__main__":
    s = "你好，Python"
    encoded = s.encode("utf-8")
    decoded = encoded.decode("utf-8")

    print(encoded)
    print(decoded)
