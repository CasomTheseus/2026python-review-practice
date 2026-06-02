"""20. 综合题：学生管理系统（OOP + 异常处理）

题目：使用面向对象方式管理学生信息。
"""


class Student:
    def __init__(self, sid, name):
        self.sid = sid
        self.name = name


class System:
    def __init__(self):
        self.students = {}

    def add(self, sid, name):
        if sid in self.students:
            raise ValueError("Student exists")
        self.students[sid] = Student(sid, name)


if __name__ == "__main__":
    sys = System()
    sys.add(1, "Alice")
    print(sys.students[1].name)
