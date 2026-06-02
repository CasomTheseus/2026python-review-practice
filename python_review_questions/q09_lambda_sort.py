"""9. lambda 表达式排序

题目：按学生成绩从高到低排序。
"""


if __name__ == "__main__":
    students = [("Alice", 85), ("Bob", 92), ("Charlie", 78)]
    students.sort(key=lambda x: x[1], reverse=True)
    print(students)
