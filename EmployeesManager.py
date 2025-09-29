from utility import *
from Employee import *


class EmployeesManager:
    def __init__(self):
        self.employees = [
            Employee("E001", "Alice", "Developer", "IT", 25, 50000),
            Employee("E002", "Bob", "Manager", "HR", 30, 60000)
        ]

    def add_employee(self, emp):
        self.employees.append(emp)

    def list_employee(self):
        if len(self.employees) == 0:
            print("\nEmployee list is empty !")
            return
        else:
            return self.employees

    def delete_employees_with_age(self, age_from, age_to):
        to_delete = [emp for emp in self.employees if age_from <= emp.age <= age_to]
        for emp in to_delete:
            print(f"\tDeleting employee {emp.name}")
            self.employees.remove(emp)

    def find_employee_by_name(self, name):
        for emp in self.employees:
            if emp.name.lower() == name.lower():
                return emp
        return None

    def update_salary_by_name(self, name, salary):
        emp = self.find_employee_by_name(name)
        if emp is None:
            print('Error: No employee found')
        else:
            emp.salary = salary
