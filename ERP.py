from course import Course
from student import Student


class ERP:
    def __init__(self):
        self.students = {}
        self.courses = {}

    # Add student
    def add_student(self, sid, name):
        if sid in self.students:
            print("Student already exists")
            return
        self.students[sid] = Student(sid, name)
        print("Student added")

    # Add multiple subjects
    def add_subjects(self):
        n = int(input("How many subjects to add: "))
        for _ in range(n):
            code = input("Subject code: ")
            title = input("Subject title: ")
            schedule = input("Schedule (Mon 9-11): ")

            self.courses[code] = Course(code, title, schedule)
            print(code, "added")

    # Parse schedule
    def parse_schedule(self, schedule):
        day, time = schedule.split()
        start, end = time.split("-")
        return day, int(start), int(end)

    # Check clash
    def clash(self, student, new_course):
        n_day, n_start, n_end = self.parse_schedule(new_course.schedule)

        for c in student.courses:
            c_day, c_start, c_end = self.parse_schedule(c.schedule)
            if n_day == c_day:
                if not (n_end <= c_start or c_end <= n_start):
                    return True
        return False

    # Register
    def register_course(self, sid, code):
        if sid not in self.students:
            print("Student not found")
            return

        if code not in self.courses:
            print("Subject not found")
            return

        student = self.students[sid]
        course = self.courses[code]

        if course in student.courses:
            print("Already registered")
            return

        if self.clash(student, course):
            print("Timetable clash")
            return

        student.courses.append(course)
        print("Registered:", code)

    # Timetable
    def view_timetable(self, sid):
        if sid not in self.students:
            print("Student not found")
            return

        student = self.students[sid]

        if not student.courses:
            print("No subjects registered")
            return

        print("\n===== TIMETABLE =====")
        print("Day      Time      Subject")
        print("-----------------------------")

        courses = sorted(student.courses,
                         key=lambda c: self.parse_schedule(c.schedule))

        for c in courses:
            day, start, end = self.parse_schedule(c.schedule)
            print(f"{day:<8}{start}-{end:<9}{c.code} ({c.title})")