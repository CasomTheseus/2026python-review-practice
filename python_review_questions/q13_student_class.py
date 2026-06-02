"""13. 类与实例属性

题目：定义一个学生类，包含姓名和成绩。
"""


class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def grade(self):
        return "A" if self.score >= 90 else "B"


if __name__ == "__main__":
    s = Student("Tom", 95)
    print(s.grade())
