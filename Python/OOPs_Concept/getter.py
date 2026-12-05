class Employee:
    def __init__(self, name):
        self.name = name

    @property
    def employee_name(self):
        return self.name


emp = Employee("Rahul")

print(emp.employee_name)