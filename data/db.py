
students = []
courses = []
enrollments = []


def save_student(student):
    students.append(student)


def save_course(course):
    courses.append(course)


def enroll_student(student_name, course_name):
    enrollments.append({"student": student_name, "course": course_name})


def get_students():
    return students


def get_courses():
    return courses


def get_enrollments():
    return enrollments
