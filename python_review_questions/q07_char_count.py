"""7. 统计字符串中每个字符频率（忽略大小写）

题目：不区分大小写统计字符出现次数。
"""


def char_count(s):
    s = s.lower()
    return {c: s.count(c) for c in set(s)}


if __name__ == "__main__":
    print(char_count("Hello World"))
