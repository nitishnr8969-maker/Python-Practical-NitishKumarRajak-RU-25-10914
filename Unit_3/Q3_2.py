# Name:Nitish Kumar Rajak
# ERP ID: RU-25-10914
# Unit: 3
# Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department,
              self.calculate_salary())

class FullTimeEmployee(Employee):
    def calculate_salary(self):
        hra = self.base_salary * 0.12
        da = self.base_salary * 0.08
        bonus = 2000
        return self.base_salary + hra + da + bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, rate)
        self.hours = hours

    def calculate_salary(self):
        return self.base_salary * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance

    def calculate_salary(self):
        return self.base_salary * self.attendance

employees = [
    FullTimeEmployee(1, "Asha", "Math", 40000),
    PartTimeEmployee(2, "Ravi", "Physics", 500, 60),
    Intern(3, "Neha", "IT", 10000, 0.9)
]

print("Monthly Payroll")

for employee in employees:
    employee.display_info()

print("Total expenditure:", sum(e.calculate_salary() for e in employees))