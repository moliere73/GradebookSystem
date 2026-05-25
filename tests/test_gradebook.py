import os
import sys

import pytest

# Ensure local package imports work when tests are executed from the tests folder.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from gradebook.assignment import Assignment
from gradebook.course import Course
from gradebook.enums import Category
from gradebook.gradebook import Gradebook
from gradebook.student import Student


def build_course(course_name: str, credit_hours: int, weights: dict[Category, float]) -> Course:
    return Course(course_name=course_name, credit_hours=credit_hours, weights=weights)


# Student and enrollment behavior

def test_add_student_registers_student_in_gradebook() -> None:
    gradebook = Gradebook()
    student = gradebook.add_student("S300", "Test Student")

    assert isinstance(student, Student)
    assert student.student_id == "S300"
    assert gradebook.students["S300"].name == "Test Student"


def test_enroll_student_in_course_adds_course_to_student() -> None:
    gradebook = Gradebook()
    gradebook.add_student("S301", "Enroll Student")
    course = build_course(
        course_name="Chemistry",
        credit_hours=3,
        weights={Category.HOMEWORK: 0.4, Category.FINAL_EXAM: 0.6},
    )

    gradebook.enroll_in_course("S301", course)

    student = gradebook.students["S301"]
    assert "Chemistry" in student.courses
    assert student.get_course("Chemistry") is course


# Assignment handling and grade retrieval

def test_add_assignment_to_course_records_assignment_successfully() -> None:
    gradebook = Gradebook()
    gradebook.add_student("S302", "Assignment Student")
    course = build_course(
        course_name="English",
        credit_hours=3,
        weights={Category.HOMEWORK: 0.5, Category.FINAL_EXAM: 0.5},
    )
    gradebook.enroll_in_course("S302", course)

    assignment = Assignment(
        name="Paper",
        points_earned=45.0,
        points_possible=50.0,
        category=Category.HOMEWORK,
    )
    gradebook.add_assignment("S302", "English", assignment)

    assert len(course.assignments) == 1
    assert course.assignments[0].name == "Paper"
    assert course.assignments[0].points_earned == 45.0


def test_retrieve_course_grade_returns_letter_grade_for_course() -> None:
    gradebook = Gradebook()
    gradebook.add_student("S303", "Grade Student")
    course = build_course(
        course_name="History",
        credit_hours=3,
        weights={Category.HOMEWORK: 0.3, Category.FINAL_EXAM: 0.7},
    )
    gradebook.enroll_in_course("S303", course)
    gradebook.add_assignment(
        "S303",
        "History",
        Assignment(
            name="Essay",
            points_earned=42.0,
            points_possible=50.0,
            category=Category.HOMEWORK,
        ),
    )
    gradebook.add_assignment(
        "S303",
        "History",
        Assignment(
            name="Final Exam",
            points_earned=88.0,
            points_possible=100.0,
            category=Category.FINAL_EXAM,
        ),
    )

    letter_grade = gradebook.get_course_grade("S303", "History")

    assert letter_grade.name == "B"


# Error handling

def test_adding_assignment_to_nonexistent_course_raises_value_error() -> None:
    gradebook = Gradebook()
    gradebook.add_student("S304", "Missing Course Student")

    with pytest.raises(ValueError, match="Student S304 is not enrolled in Spanish"):
        gradebook.add_assignment(
            "S304",
            "Spanish",
            Assignment(
                name="Quiz",
                points_earned=10.0,
                points_possible=10.0,
                category=Category.QUIZZES,
            ),
        )


def test_enrolling_nonexistent_student_raises_value_error() -> None:
    gradebook = Gradebook()
    course = build_course(
        course_name="Geometry",
        credit_hours=3,
        weights={Category.HOMEWORK: 0.5, Category.FINAL_EXAM: 0.5},
    )

    with pytest.raises(ValueError, match="Student with ID S305 not found"):
        gradebook.enroll_in_course("S305", course)


# Transcript generation

def test_generate_transcript_includes_course_grade_and_gpa() -> None:
    gradebook = Gradebook()
    gradebook.add_student("S306", "Transcript Student")
    course = build_course(
        course_name="Psychology",
        credit_hours=3,
        weights={Category.HOMEWORK: 0.4, Category.FINAL_EXAM: 0.6},
    )
    gradebook.enroll_in_course("S306", course)
    gradebook.add_assignment(
        "S306",
        "Psychology",
        Assignment(
            name="Reflection",
            points_earned=18.0,
            points_possible=20.0,
            category=Category.HOMEWORK,
        ),
    )
    gradebook.add_assignment(
        "S306",
        "Psychology",
        Assignment(
            name="Final Exam",
            points_earned=85.0,
            points_possible=100.0,
            category=Category.FINAL_EXAM,
        ),
    )

    transcript = gradebook.generate_transcript("S306")

    assert "Psychology" in transcript
    assert "B" in transcript
    assert "GPA: 3.00 / 4.00" in transcript
