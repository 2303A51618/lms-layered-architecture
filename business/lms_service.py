
import data.db as db


def add_student(name):
    if not name:
        return "⚠️ Student name cannot be empty."

    student = {"name": name}
    db.save_student(student)
    return f"✅ Student '{name}' registered successfully!"


def add_course(course):
    if not course:
        return "⚠️ Course name cannot be empty."

    db.save_course(course)
    return f"✅ Course '{course}' added successfully!"


def enroll(student_name, course_name):
    if student_name not in [s["name"] for s in db.get_students()]:
        return "❌ Student not found."

    if course_name not in db.get_courses():
        return "❌ Course not found."

    db.enroll_student(student_name, course_name)
    return f"🎓 Student '{student_name}' enrolled in '{course_name}' successfully!"


def list_students():
    return db.get_students()


def list_courses():
    return db.get_courses()


def list_enrollments():
    return db.get_enrollments()
