import os
import sys
from decimal import Decimal

import pytest

# Ensure local package import works when tests run from the gradebook-system folder.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from gradebook.assignment import Assignment
from gradebook.course import Course
from gradebook.enums import Category, LetterGrade


def build_course(weights: dict[Category, float]) -> Course:
    return Course(course_name="Sample Course", credit_hours=3, weights=weights)


def test_adding_assignments_updates_course_assignment_list() -> None:
    course = build_course(
        {
            Category.HOMEWORK: 0.4,
            Category.QUIZZES: 0.3,
            Category.FINAL_EXAM: 0.3,
        }
    )

    assignment = Assignment(
        name="Homework 1",
        points_earned=18.0,
        points_possible=20.0,
        category=Category.HOMEWORK,
    )

    course.add_assignment(assignment)

    assert len(course.assignments) == 1
    assert course.assignments[0] is assignment


def test_category_average_calculation_returns_correct_percentage() -> None:
    course = build_course(
        {
            Category.HOMEWORK: 0.5,
            Category.QUIZZES: 0.5,
        }
    )

    course.add_assignment(
        Assignment(
            name="Homework 1",
            points_earned=45.0,
            points_possible=50.0,
            category=Category.HOMEWORK,
        )
    )
    course.add_assignment(
        Assignment(
            name="Homework 2",
            points_earned=18.0,
            points_possible=20.0,
            category=Category.HOMEWORK,
        )
    )

    average = course.get_category_average(Category.HOMEWORK)

    assert average == pytest.approx(90.0)


def test_weighted_final_course_grade_calculation_with_different_weights() -> None:
    course = build_course(
        {
            Category.HOMEWORK: 0.25,
            Category.QUIZZES: 0.25,
            Category.MIDTERM: 0.25,
            Category.FINAL_EXAM: 0.25,
        }
    )

    course.add_assignment(
        Assignment(
            name="Homework 1",
            points_earned=18.0,
            points_possible=20.0,
            category=Category.HOMEWORK,
        )
    )
    course.add_assignment(
        Assignment(
            name="Quiz 1",
            points_earned=15.0,
            points_possible=20.0,
            category=Category.QUIZZES,
        )
    )
    course.add_assignment(
        Assignment(
            name="Midterm",
            points_earned=75.0,
            points_possible=100.0,
            category=Category.MIDTERM,
        )
    )
    course.add_assignment(
        Assignment(
            name="Final Exam",
            points_earned=88.0,
            points_possible=100.0,
            category=Category.FINAL_EXAM,
        )
    )

    final_grade = course.get_course_grade()

    expected = (
        (90.0 * 0.25)
        + (75.0 * 0.25)
        + (75.0 * 0.25)
        + (88.0 * 0.25)
    )
    assert final_grade == pytest.approx(expected)


def test_letter_grade_conversion_returns_correct_grade() -> None:
    course = build_course(
        {
            Category.HOMEWORK: 0.3,
            Category.FINAL_EXAM: 0.7,
        }
    )

    course.add_assignment(
        Assignment(
            name="Homework 1",
            points_earned=27.0,
            points_possible=30.0,
            category=Category.HOMEWORK,
        )
    )
    course.add_assignment(
        Assignment(
            name="Final Exam",
            points_earned=88.0,
            points_possible=100.0,
            category=Category.FINAL_EXAM,
        )
    )

    assert course.get_letter_grade() == LetterGrade.B


def test_multiple_assignments_in_same_category_accumulate_correctly() -> None:
    course = build_course(
        {
            Category.HOMEWORK: 0.5,
            Category.QUIZZES: 0.5,
        }
    )

    course.add_assignment(
        Assignment(
            name="Homework 1",
            points_earned=18.0,
            points_possible=20.0,
            category=Category.HOMEWORK,
        )
    )
    course.add_assignment(
        Assignment(
            name="Homework 2",
            points_earned=17.0,
            points_possible=20.0,
            category=Category.HOMEWORK,
        )
    )

    homework_average = course.get_category_average(Category.HOMEWORK)

    assert homework_average == pytest.approx(87.5)


def test_empty_category_is_excluded_from_final_grade() -> None:
    course = build_course(
        {
            Category.HOMEWORK: 0.4,
            Category.QUIZZES: 0.4,
            Category.FINAL_EXAM: 0.2,
        }
    )

    course.add_assignment(
        Assignment(
            name="Homework 1",
            points_earned=18.0,
            points_possible=20.0,
            category=Category.HOMEWORK,
        )
    )
    course.add_assignment(
        Assignment(
            name="Quiz 1",
            points_earned=16.0,
            points_possible=20.0,
            category=Category.QUIZZES,
        )
    )

    final_grade = course.get_course_grade()

    expected = 85.0
    assert final_grade == pytest.approx(expected)
 

