import json

FILE_NAME = "employees.json"

# 1. Open and read the JSON file
with open(FILE_NAME, "r", encoding="utf-8") as file:
    employees = json.load(file)

# 2. Display all employees
print("Current Employees:")
for emp in employees:
    print(f"ID: {emp['id']} | Name: {emp['name']} | Dept: {emp['department']} | Salary: {emp['salary']}")

# 3. Update one employee's salary (e.g., ID 102 -> 54000)
target_id = 102
new_salary = 54000
updated = False

for emp in employees:
    if emp["id"] == target_id:
        emp["salary"] = new_salary
        updated = True
        break

if not updated:
    print(f"\nEmployee with ID {target_id} not found.")

# 4. Save the updated list back into employees.json
with open(FILE_NAME, "w", encoding="utf-8") as file:
    json.dump(employees, file, indent=2)

print(f"\nUpdated salary for ID {target_id} to {new_salary} and saved to {FILE_NAME}.")