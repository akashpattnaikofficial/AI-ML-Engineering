class Employee:
    def __init__(self, name):
        self.name = name

    @property
    def employee_name(self):
        return self.name

    @employee_name.deleter
    def employee_name(self):
        print("Deleting employee name")
        del self.name


emp = Employee("Rahul")

del emp.employee_name

print(emp.name)