from employee import Employee, Manager, Intern
from remote import RemoteIntern

def main():
    emp = Employee(1, "Alice", "Brown", "2024-01-10", "Developer", 4000, "IT")
    mgr = Manager(2, "Bob", "Smith", "2023-05-20", "Team Lead", 6000, "IT")
    intern = Intern(3, "Carol", "White", "2024-09-01", "Intern", 1500, "IT", 6)
    remote_intern = RemoteIntern(4, "David", "Green", "2024-07-01", "Intern", 600, "IT", 6, "Ukraine", "EET", "Zoom")

    # Менеджер додає команду
    mgr.add_employee_to_team(emp)
    mgr.add_employee_to_team(intern)
    mgr.add_employee_to_team(remote_intern)

    print(emp.full_name, "-", emp.profession_info)
    print(f"Salary: {emp.salary_info}, Tax: {Employee.calculate_tax(emp.salary_info)}\n")

    print(mgr.full_name, "lead the team:", mgr.show_team())
    print(f"Salary: {mgr.salary_info}, Tax: {Employee.calculate_tax(mgr.salary_info)}\n")

    print(intern.full_name, "-", intern.internship_info)
    intern.extend_internship(2)
    print("Extended internship:", intern.internship_info, "\n")

    print(remote_intern.full_name)
    print(remote_intern.work_location())
    print(remote_intern.daily_schedule(9, 17))
    print(remote_intern.communication_platform())
    remote_intern.track_hours(8)
    remote_intern.track_hours(4)
    print()

    employees = [emp, mgr, intern, remote_intern]
    for e in employees:
        if hasattr(e, "work_location"):
            print(e.full_name, "-", e.work_location())
        else:
            print(e.full_name, "-", e.department)

if __name__ == "__main__":
    main()