"""5. 打印九九乘法表（双重循环）

题目：使用双层循环打印九九乘法表。
"""


if __name__ == "__main__":
    for i in range(1, 10):
        for j in range(1, i + 1):
            print(f"{j}×{i}={i * j}", end="\t")
        print()
