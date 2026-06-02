"""3. 集合运算：共同好友

题目：给定两个集合表示两个用户的好友，求共同好友。
"""


def common_friends(a, b):
    return a & b


if __name__ == "__main__":
    print(common_friends({1, 2, 3}, {2, 3, 4}))
