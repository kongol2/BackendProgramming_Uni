class Employee:
    def __init__(self, emp_id, first_name, last_name, hire_date, profession, salary, department):
        self._employee_id = emp_id
        self._first_name = first_name
        self._last_name = last_name
        self._hire_date = hire_date
        self._profession = profession
        self._salary = salary
        self._department = department

    @property
    def full_name(self):
        return f"{self._first_name} {self._last_name}"

    @property
    def emp_id(self):
        return self._employee_id

    @property
    def hire_date_info(self):
        return self._hire_date

    @property
    def profession_info(self):
        return self._profession

    @property
    def salary_info(self):
        return self._salary

    @property
    def department(self):
        return self._department

    @salary_info.setter
    def salary_info(self, new_salary):
        if new_salary < 0:
            raise ValueError("Salary cannot be negative")
        self._salary = new_salary

    @department.setter
    def department(self, new_department):
        self._department = new_department

    @staticmethod
    def calculate_tax(salary, rate=0.18):
        return salary * rate


class Manager(Employee):
    def __init__(self, emp_id, first_name, last_name, hire_date, profession, salary, department):
        super().__init__(emp_id, first_name, last_name, hire_date, profession, salary, department)
        self._team = []  # список співробітників, якими керує менеджер

    def add_employee_to_team(self, employee):
        if isinstance(employee, Employee):
            self._team.append(employee)
        else:
            raise TypeError("Can add only class Employee")

    def show_team(self):
        return [member.full_name for member in self._team]


class Intern(Employee):
    def __init__(self, emp_id, first_name, last_name, hire_date, profession, salary, department, internship_months):
        super().__init__(emp_id, first_name, last_name, hire_date, profession, salary, department)
        self._internship_months = internship_months

    @property
    def internship_info(self):
        return f"Internship duration: {self._internship_months} months"

    def extend_internship(self, extra_months):
        self._internship_months += extra_months
