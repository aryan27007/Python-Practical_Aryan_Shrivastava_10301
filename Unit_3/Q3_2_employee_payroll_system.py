# Aryan Shrivastava
# RU-25-10301
# aryan.shrivastava@rungta.org

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<12}{self.department:<12}{'Employee':<14}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct, da_pct, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = bonus

    def calculate_salary(self):
        hra = self.base_salary * self.hra_pct / 100
        da = self.base_salary * self.da_pct / 100
        return self.base_salary + hra + da + self.bonus

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<12}{self.department:<12}{'Full-Time':<14}"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<12}{self.department:<12}{'Part-Time':<14}"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * self.attendance_pct / 100

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<12}{self.department:<12}{'Intern':<14}"


staff = [
    FullTimeEmployee(101, "Anita", "CSE", 60000, 20, 10, 5000),
    FullTimeEmployee(102, "Rohit", "Maths", 55000, 20, 10, 3000),
    PartTimeEmployee(201, "Kavya", "Physics", 500, 80),
    PartTimeEmployee(202, "Imran", "CSE", 450, 95),
    Intern(301, "Sneha", "CSE", 12000, 90),
    Intern(302, "Dev", "Admin", 10000, 75),
]

print(f"{'ID':<6}{'Name':<12}{'Dept':<12}{'Type':<14}{'Salary':>12}")
print("-" * 56)
total = 0
for person in staff:
    salary = person.calculate_salary()
    total += salary
    print(f"{person.display_info()}{salary:>12.2f}")
print("-" * 56)
print(f"{'Total monthly expenditure':<44}{total:>12.2f}")
