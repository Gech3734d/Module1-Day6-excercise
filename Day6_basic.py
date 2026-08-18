# Single Responsibility principle
class Employee:
    def calculate_salary(self):
        print("Calculating salary...")

    def save_to_file(self):
        print("Saving employee data to file...")

    def send_email(self):
        print("Sending email to employee...")

#  After Follow SPR principle

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class SalaryCalculator:
    def calculate_salary(self, employee):
        print(f"Salary of {employee.name}: {employee.salary}")


class EmployeeFileManager:
    def save_to_file(self, employee):
        print(f"Saving {employee.name}'s data to file.")


class EmailService:
    def send_email(self, employee):
        print(f"Sending email to {employee.name}.")


# Testing
emp = Employee("John", 5000)

salary = SalaryCalculator()
file = EmployeeFileManager()
email = EmailService()

salary.calculate_salary(emp)
file.save_to_file(emp)
email.send_email(emp)

#  Open/Closed principle

def calculate_bonus(employee_type):
    if employee_type == "Manager":
        return 1000
    elif employee_type == "Developer":
        return 700
    elif employee_type == "Intern":
        return 300

# After Follow OCP

class Employee:
    def calculate_bonus(self):
        pass


class Manager(Employee):
    def calculate_bonus(self):
        return 1000


class Developer(Employee):
    def calculate_bonus(self):
        return 700


class Intern(Employee):
    def calculate_bonus(self):
        return 300


# Testing
employees = [Manager(), Developer(), Intern()]

for emp in employees:
    print("Bonus:", emp.calculate_bonus())

# Liskov Substitution principle

class Bird:
    def move(self):
        print("Bird is moving.")


class FlyingBird(Bird):
    def fly(self):
        print("Bird is flying.")


class Sparrow(FlyingBird):
    pass


class Penguin(Bird):
    def move(self):
        print("Penguin is swimming.")


def make_bird_move(bird):
    bird.move()


# Testing
sparrow = Sparrow()
penguin = Penguin()

make_bird_move(sparrow)
sparrow.fly()

make_bird_move(penguin)

