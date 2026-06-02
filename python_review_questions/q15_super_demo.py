"""15. 使用 super() 调用父类方法

题目：子类重写父类方法并使用 super。
"""


class Animal:
    def speak(self):
        return "Animal speaks"


class Dog(Animal):
    def speak(self):
        return super().speak() + " and dog barks"


if __name__ == "__main__":
    print(Dog().speak())
