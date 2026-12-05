class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"{self.name} earns {self.salary}"
    def __repr__(self):
        return f"Employee('{self.name}', {self.salary})"
    def __len__(self):
        return len(self.name)
    def __add__(self, other):
        return self.salary + other.salary
    def __eq__(self, other):
        return self.name == other.name

emp1 = Employee("Rahul", 50000)
emp2 = Employee("Priya", 60000)
emp3 = Employee("Rahul", 540000)

print(emp1)
print(repr(emp1))
print(len(emp1))
print(emp1 + emp2)
print(emp1 == emp3)
print(emp1 == emp2)