"""22. 使用 lambda、filter、map 的综合数据处理

题目：过滤出列表中大于 10 的偶数，并计算它们的平方。
"""


if __name__ == "__main__":
    nums = [3, 6, 11, 14, 18, 7]

    result = list(
        map(lambda x: x**2, filter(lambda x: x > 10 and x % 2 == 0, nums))
    )

    print(result)
