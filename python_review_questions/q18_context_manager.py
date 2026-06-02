"""18. 上下文管理器

题目：使用 with 语句自动关闭文件。
"""


if __name__ == "__main__":
    with open("test.txt", "w", encoding="utf-8") as f:
        f.write("Hello Python")
