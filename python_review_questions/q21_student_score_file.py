"""21. 学生成绩管理系统（OOP + 文件 + 异常处理）

题目：从文件读取学生成绩，计算每个学生的平均分，并处理文件不存在的情况。
"""


class Student:
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores

    def avg(self):
        return int(sum(self.scores) / len(self.scores))


if __name__ == "__main__":
    try:
        with open("scores.txt", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print("File not found")
    else:
        students = []
        for line in lines:
            name, *scores = line.split()
            students.append(Student(name, list(map(int, scores))))

        for s in students:
            print(s.name, s.avg())
