"""2. 浅拷贝与深拷贝的区别演示

题目：构造一个嵌套列表，分别使用浅拷贝和深拷贝，修改原数据观察区别。
"""

import copy


if __name__ == "__main__":
    original = [[1, 2], [3, 4]]
    shallow = copy.copy(original)
    deep = copy.deepcopy(original)

    original[0][0] = 99

    print(shallow)  # 受影响
    print(deep)  # 不受影响
