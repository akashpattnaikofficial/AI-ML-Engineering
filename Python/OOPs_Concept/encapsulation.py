
class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def display_info(self):
        print(f"My name is {self.__name} and my marks are {self.__marks}")


record = Student("Akash", 98)

record.display_info()
