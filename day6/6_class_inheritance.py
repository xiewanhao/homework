class Person:
    def __init__ (self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def personaInfo(self):
        print(f"姓名:{self.name},年龄：{self.age},性别：{self.gender}")

class Student(Person):
    def __init__ (self, name, age, gender, college, class_name):
        super().__init__(name, age, gender)
        self.college = college
        self.class_name = class_name

    def personaInfo(self):
        super().personaInfo()
        print(f"学院:{self.college},班级：{self.class_name}")

    def __str__ (self):
        return f"姓名：{self.name}，年龄：{self.age}，性别：{self.gender}，学院：{self.college}，班级：{self.class_name}"
    
if __name__ == "__main__":
    student = Student("张三", 20, "男", "计算机学院", "软件工程1班")
    student.personaInfo()
    print(student)