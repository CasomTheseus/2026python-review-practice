"""1. 统计列表中各元素出现次数（字典）

题目：给定一个列表，统计每个元素出现的次数并输出结果字典。
"""


def count_elements(lst):
    result = {}
    for item in lst:
        result[item] = result.get(item, 0) + 1
    return result


if __name__ == "__main__":
    print(count_elements([1, 2, 2, 3, 3, 3]))
