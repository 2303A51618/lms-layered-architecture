
import os
import sys

# Ensure the project root (parent of this folder) is on sys.path so sibling
# packages like `business` and `data` can be imported when running
# `python app.py` from inside the `presentation` directory.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from business.lms_service import add_student, add_course, enroll, list_students, list_courses, list_enrollments


def menu():
    print("\n===== Learning Management System (LMS) =====")
    print("1. Register Student")
    print("2. Add Course")
    print("3. Enroll Student in Course")
    print("4. View All Students")
    print("5. View All Courses")
    print("6. View Enrollments")
    print("7. Exit")
    print("============================================")


while True:
    menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        print(add_student(name))

    elif choice == "2":
        course = input("Enter course name: ")
        print(add_course(course))

    elif choice == "3":
        student = input("Enter student name: ")
        course = input("Enter course name: ")
        print(enroll(student, course))

    elif choice == "4":
        print("\n👨‍🎓 Registered Students:", list_students())

    elif choice == "5":
        print("\n📚 Available Courses:", list_courses())

    elif choice == "6":
        print("\n📝 Enrollments:", list_enrollments())

    elif choice == "7":
        print("\n✅ Exiting... Goodbye!")
        break

    else:
        print("⚠️ Invalid option. Try again.")
