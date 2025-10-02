from employee import Intern

class RemoteWorker:
    def __init__(self, country, timezone, communication):
        self.country = country
        self.timezone = timezone
        self.communication = communication

    def work_location(self):
        return f"Works remotely from {self.country}, timezone {self.timezone}"


class RemoteIntern(Intern, RemoteWorker):
    def __init__(self, emp_id, first_name, last_name, hire_date, profession, salary, department, internship_months, country, timezone, communication):
        Intern.__init__(self, emp_id, first_name, last_name, hire_date, profession, salary, department, internship_months)
        RemoteWorker.__init__(self, country, timezone, communication)
        self._hours_worked = 0  # приватна властивість

    def daily_schedule(self, start_hour, end_hour):
        return f"Schedule: {start_hour}:00 - {end_hour}:00 ({self.timezone})"

    def track_hours(self, hours):
        self._hours_worked += hours
        print(f"{self.full_name} worked {hours} hours today. Total: {self._hours_worked} hours.")

    def communication_platform(self):
        return f"Uses {self.communication}, for daily meetings."