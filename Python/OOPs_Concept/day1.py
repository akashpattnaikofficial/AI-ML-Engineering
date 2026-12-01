# class Employee:
#     pass

# emp_1 = Employee()
# emp_2 = Employee()

# print(emp_1)
# print(emp_2)

# emp_1.first = "John"
# emp_1.last = "Doe"
# emp_1.email = "john.doe@company.com"

# emp_2.first = "Jane"
# emp_2.last = "Smith"
# emp_2.email = "jane.smith@company.com"

# print(emp_1.email)
# print(emp_2.email)



class Employee:
    def __init__(self, first, last):
        self.first = first
        self.last = last
        self.email = f"{first.lower()}.{last.lower()}@company.com"
    def fullname(self):
        return f"{self.first} {self.last}"

# Create objects outside the class
emp_1 = Employee("John", "Doe")
emp_2 = Employee("Jane", "Smith")

# Access object attributes
print(emp_1.email)
print(emp_2.email)
print(emp_1.fullname)

Employee.fullname(emp_2)  # This is also valid, but not the preferred way to call the method

