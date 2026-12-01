
class EmployeeAttendance:

    def __init__(self, employee_name, attendance):
        self.employee_name = employee_name
        self.attendance = attendance

    def count_present(self):
        return self.attendance.count('P')

    def calculate_attendance_percentage(self):
        return (self.count_present() / 5) * 100

    def display_attendance(self):
        print("Employee Name:", self.employee_name)
        print("Attendance:", self.attendance)
        print("Present Days:", self.count_present())
        print("Attendance Percentage:", self.calculate_attendance_percentage(), "%")


name = input("Enter employee name: ")

attendance = []
for i in range(5):
    day = input("Enter P or A: ").upper()
    attendance.append(day)

emp = EmployeeAttendance(name, attendance)

emp.display_attendance()
