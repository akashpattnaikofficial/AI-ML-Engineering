# numbers = [5, 10, 15, 27, 25, 39, 35, 41, 45, 50]
# total_even = 0
# largest = max(numbers)
# for number in numbers:
#     if number % 2 == 0:
#         total_even += number
#         print(f"{number} is even.")

#     else:
#         print(f"{number} is odd.")

# print(f"Total even numbers: {total_even}")
# print(f"Largest number in the list: {largest}")



# def calculate_salary(employee_name, basic_salary, bonus):
#     total_salary = basic_salary + bonus

#     employee_details = {
#         "employee_name": employee_name,
#         "basic_salary": basic_salary,
#         "bonus": bonus,
#         "total_salary": total_salary
#     }

#     return employee_details


# result = calculate_salary("John Doe", 50000, 5000)

# print(result)
# print("Employee Name:", result["employee_name"])
# print("Basic Salary:", result["basic_salary"])
# print("Bonus:", result["bonus"])
# print("Total Salary:", result["total_salary"])


# class Employee:
#     company = "Google"

#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
    
#     def display_info(self):
#         print(f"Name: {self.name}, Salary: {self.salary}, Company: {self.company}")

#     @classmethod
#     def change_company(cls, new_company):
#         cls.company = new_company  # Update the class variable for company name

# Employee.change_company("Microsoft")  # Change the company name for all instances
# emp1 = Employee("Alice", 50000)
# emp2 = Employee("Bob", 60000)
# emp3 = Employee("Charlie", 70000)
# emp1.display_info()
# emp2.display_info()
# emp3.display_info()


# class Employee:

#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def display_info(self):
#         print(f"Name: {self.name}, Salary: {self.salary}")

# class Developer(Employee):

#     def __init__(self, name, salary, programming_language):
#         super().__init__(name, salary)
#         self.programming_language = programming_language

#     def display_info(self):
#         super().display_info()
#         print(f"Programming Language: {self.programming_language}")

# class Manager(Employee):

#     def __init__(self, name, salary, team_size):
#         super().__init__(name, salary)
#         self.team_size = team_size  

#     def display_info(self):
#         super().display_info()
#         print(f"Team Size: {self.team_size}")

# dev = Developer("Alice", 70000, "Python")
# mgr = Manager("Bob", 90000, 5)

# dev.display_info()
# mgr.display_info()


# class Student:
#     school_name = "ABC School"

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def display_info(self):
#         print(f"Name: {self.name}, Age: {self.age}, School: {self.school_name}")

#     @classmethod
#     def change_school(cls, new_school):
#         cls.school_name = new_school  # Update the class variable for school name

# Student.change_school("XYZ School")  # Change the school name for all instances
# student1 = Student("Alice", 15)
# student2 = Student("Bob", 16)
# student1.display_info()
# student2.display_info()


# class Calculator:
#     @staticmethod
#     def add(a, b):
#         return a + b

#     @staticmethod
#     def subtract(a, b):
#         return a - b

#     @staticmethod
#     def multiply(a, b):
#         return a * b

#     @staticmethod
#     def divide(a, b):
#         if b != 0:
#             return a / b
#         else:
#             return "Error: Division by zero is not allowed."

# claculator = Calculator()
# result_add = claculator.add(10, 5)
# result_subtract = claculator.subtract(10, 5)
# result_multiply = claculator.multiply(10, 5)
# result_divide = claculator.divide(10, 5)

# print(f"Addition: {result_add}")
# print(f"Subtraction: {result_subtract}")
# print(f"Multiplication: {result_multiply}")
# print(f"Division: {result_divide}")



# class Employee:

#     def __init__(self, salary):
#         self.salary = salary

#     def display_info(self):
#         print(f"Salary: {self.salary}")

#     @property
#     def salary(self):
#         return self._salary

#     @salary.setter
#     def salary(self, value):
#         if value < 0:
#             raise ValueError("Salary cannot be negative.")
#         self._salary = value


# obj = Employee(50000)
# obj.salary = 60000

# print(obj.salary)
# obj.display_info()




class Employee:
    # Class variable
    company = "Google"

    def __init__(self, name, salary):
        # Instance variables
        self.name = name
        self.salary = salary

    # Getter
    @property
    def salary(self):
        return self._salary

    # Setter
    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative.")
        self._salary = value

    # Instance method
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")
        print(f"Company: {self.company}")

    # Class method
    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

    # Static method
    @staticmethod
    def is_valid_salary(salary):
        return salary >= 0


# Child class: Developer
class Developer(Employee):

    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    # Method overriding
    def display_info(self):
        super().display_info()
        print(f"Programming Language: {self.programming_language}")


# Child class: Manager
class Manager(Employee):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    # Method overriding
    def display_info(self):
        super().display_info()
        print(f"Team Size: {self.team_size}")


# Change company name
Employee.change_company("Microsoft")

# Create objects
dev = Developer("Alice", 70000, "Python")
mgr = Manager("Bob", 90000, 5)

# Display information
print("=== Developer Details ===")
dev.display_info()

print("\n=== Manager Details ===")
mgr.display_info()

# Update salary using setter
print("\n=== Salary Update ===")
dev.salary = 80000
print("Updated Salary:", dev.salary)

# Validate salary using static method
print("\n=== Salary Validation ===")
print(Employee.is_valid_salary(-5000))
print(Employee.is_valid_salary(50000))
