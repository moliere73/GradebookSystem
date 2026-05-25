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


def build_course(weights: dict[Category, float], course_name: str = "Edge Case Course") -> Course:
    return Course(course_name=course_name, credit_hours=3, weights=weights)


def test_get_category_average_returns_zero_when_no_assignments_exist() -> None:
    course = build_course(
        {
            Category.HOMEWORK: 0.5,
            Category.QUIZZES: 0.5,
        }
    )

    assert course.get_category_average(Category.HOMEWORK) == 0.0


def test_course_grade_returns_zero_for_course_with_no_assignments() -> None:
    course = build_course(
        {
            Category.HOMEWORK: 0.4,
            Category.QUIZZES: 0.4,
            Category.FINAL_EXAM: 0.2,
        }
    )

    assert course.get_course_grade() == 0.0
    assert course.get_letter_grade().name == "F"


def test_calculate_gpa_handles_zero_credit_hours_without_division_by_zero() -> None:
    gradebook = Gradebook()
    student = gradebook.add_student("S100", "Edge Case")
    zero_credit_course = Course(
        course_name="Zero Credit",
        credit_hours=0,
        weights={Category.HOMEWORK: 1.0},
    )
    student.enroll_course(zero_credit_course)

    assert gradebook.calculate_gpa("S100") == 0.0


def test_assignment_rejects_invalid_points_possible_values() -> None:
    with pytest.raises(ValueError, match="points_possible must be greater than 0"):
        Assignment(
            name="Invalid Assignment",
            points_earned=10.0,
            points_possible=0.0,
            category=Category.HOMEWORK,
        )


def test_assignment_rejects_negative_points_earned() -> None:
    with pytest.raises(ValueError, match="points_earned cannot be negative"):
        Assignment(
            name="Invalid Assignment",
            points_earned=-5.0,
            points_possible=20.0,
            category=Category.HOMEWORK,
        )


def test_invalid_student_lookup_raises_value_error() -> None:
    gradebook = Gradebook()

    with pytest.raises(ValueError, match="Student with ID S999 not found"):
        gradebook.calculate_gpa("S999")


def test_invalid_course_lookup_raises_value_error() -> None:
    gradebook = Gradebook()
    gradebook.add_student("S101", "No Course Student")

    with pytest.raises(ValueError, match="Student S101 is not enrolled in Physics"):
        gradebook.add_assignment(
            "S101",
            "Physics",
            Assignment(
                name="Homework 1",
                points_earned=10.0,
                points_possible=10.0,
                category=Category.HOMEWORK,
            ),
        )


def test_duplicate_student_addition_raises_value_error() -> None:
    gradebook = Gradebook()
    gradebook.add_student("S102", "Duplicate Student")

    with pytest.raises(ValueError, match="Student with ID S102 already exists"):
        gradebook.add_student("S102", "Duplicate Student")


def test_duplicate_course_enrollment_raises_value_error() -> None:
    gradebook = Gradebook()
    gradebook.add_student("S103", "Repeated Course")
    course = build_course({Category.HOMEWORK: 1.0}, course_name="Repeat Course")
    gradebook.enroll_in_course("S103", course)

    with pytest.raises(ValueError, match="Student is already enrolled in Repeat Course"):
        gradebook.enroll_in_course("S103", course)
