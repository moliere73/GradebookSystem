'''
create main.py demo for a gradebook system
3 students 
each enrolled in 2-3 courses 
multiple assignments per course 
include missing categories 
print transcript for each student
'''
from gradebook.assignment import Assignment
from gradebook.course import Course
from gradebook.enums import Category
from gradebook.gradebook import Gradebook


def build_course(course_name: str, credit_hours: int) -> Course:
    weights = {
        Category.HOMEWORK: 0.30,
        Category.QUIZZES: 0.20,
        Category.MIDTERM: 0.25,
        Category.FINAL_EXAM: 0.25,
    }
    return Course(course_name=course_name, credit_hours=credit_hours, weights=weights)


def main() -> None:
    gradebook = Gradebook()

    # Students
    student_ids = ["S001", "S002", "S003"]
    gradebook.add_student(student_ids[0], "Avery Johnson")
    gradebook.add_student(student_ids[1], "Brianna Lee")
    gradebook.add_student(student_ids[2], "Cameron Smith")

    # Courses with category weights. Some categories will be missing assignments.
    math = build_course("Calculus", credit_hours=4)
    biology = build_course("Biology", credit_hours=3)
    english = build_course("English Literature", credit_hours=3)
    history = build_course("World History", credit_hours=2)
    programming = build_course("Intro to Programming", credit_hours=4)
    art = build_course("Art Appreciation", credit_hours=2)

    # Enrollment
    gradebook.enroll_in_course(student_ids[0], math)
    gradebook.enroll_in_course(student_ids[0], biology)

    gradebook.enroll_in_course(student_ids[1], english)
    gradebook.enroll_in_course(student_ids[1], history)
    gradebook.enroll_in_course(student_ids[1], art)

    gradebook.enroll_in_course(student_ids[2], programming)
    gradebook.enroll_in_course(student_ids[2], biology)

    # Assignments for Avery: missing final exam in Biology.
    gradebook.add_assignment(
        student_ids[0],
        "Calculus",
        Assignment(
            name="Homework 1",
            points_earned=18.0,
            points_possible=20.0,
            category=Category.HOMEWORK,
        ),
    )
    gradebook.add_assignment(
        student_ids[0],
        "Calculus",
        Assignment(
            name="Quiz 1",
            points_earned=15.0,
            points_possible=20.0,
            category=Category.QUIZZES,
        ),
    )
    gradebook.add_assignment(
        student_ids[0],
        "Calculus",
        Assignment(
            name="Midterm",
            points_earned=78.0,
            points_possible=100.0,
            category=Category.MIDTERM,
        ),
    )
    gradebook.add_assignment(
        student_ids[0],
        "Biology",
        Assignment(
            name="Homework 1",
            points_earned=20.0,
            points_possible=25.0,
            category=Category.HOMEWORK,
        ),
    )
    gradebook.add_assignment(
        student_ids[0],
        "Biology",
        Assignment(
            name="Quiz 1",
            points_earned=17.0,
            points_possible=20.0,
            category=Category.QUIZZES,
        ),
    )
    gradebook.add_assignment(
        student_ids[0],
        "Biology",
        Assignment(
            name="Midterm",
            points_earned=82.0,
            points_possible=100.0,
            category=Category.MIDTERM,
        ),
    )

    # Assignments for Brianna: missing midterm in Art and no final exam in History.
    gradebook.add_assignment(
        student_ids[1],
        "English Literature",
        Assignment(
            name="Homework 1",
            points_earned=28.0,
            points_possible=30.0,
            category=Category.HOMEWORK,
        ),
    )
    gradebook.add_assignment(
        student_ids[1],
        "English Literature",
        Assignment(
            name="Quiz 1",
            points_earned=18.0,
            points_possible=20.0,
            category=Category.QUIZZES,
        ),
    )
    gradebook.add_assignment(
        student_ids[1],
        "English Literature",
        Assignment(
            name="Final Exam",
            points_earned=85.0,
            points_possible=100.0,
            category=Category.FINAL_EXAM,
        ),
    )
    gradebook.add_assignment(
        student_ids[1],
        "World History",
        Assignment(
            name="Homework 1",
            points_earned=18.0,
            points_possible=20.0,
            category=Category.HOMEWORK,
        ),
    )
    gradebook.add_assignment(
        student_ids[1],
        "World History",
        Assignment(
            name="Quiz 1",
            points_earned=16.0,
            points_possible=20.0,
            category=Category.QUIZZES,
        ),
    )
    gradebook.add_assignment(
        student_ids[1],
        "Art Appreciation",
        Assignment(
            name="Project 1",
            points_earned=25.0,
            points_possible=30.0,
            category=Category.HOMEWORK,
        ),
    )

    # Assignments for Cameron: missing homework in Programming and missing final exam in Biology.
    gradebook.add_assignment(
        student_ids[2],
        "Intro to Programming",
        Assignment(
            name="Quiz 1",
            points_earned=14.0,
            points_possible=20.0,
            category=Category.QUIZZES,
        ),
    )
    gradebook.add_assignment(
        student_ids[2],
        "Intro to Programming",
        Assignment(
            name="Midterm",
            points_earned=88.0,
            points_possible=100.0,
            category=Category.MIDTERM,
        ),
    )
    gradebook.add_assignment(
        student_ids[2],
        "Intro to Programming",
        Assignment(
            name="Final Exam",
            points_earned=92.0,
            points_possible=100.0,
            category=Category.FINAL_EXAM,
        ),
    )
    gradebook.add_assignment(
        student_ids[2],
        "Biology",
        Assignment(
            name="Homework 1",
            points_earned=22.0,
            points_possible=25.0,
            category=Category.HOMEWORK,
        ),
    )
    gradebook.add_assignment(
        student_ids[2],
        "Biology",
        Assignment(
            name="Quiz 1",
            points_earned=19.0,
            points_possible=20.0,
            category=Category.QUIZZES,
        ),
    )

    # Print transcripts for each student.
    for student_id in student_ids:
        print(gradebook.generate_transcript(student_id))
        print()


if __name__ == "__main__":
    main()
