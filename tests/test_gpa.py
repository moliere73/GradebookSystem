import os
import sys

import pytest

# Ensure local package imports work when tests are executed from the tests folder.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from gradebook.assignment import Assignment
from gradebook.course import Course
from gradebook.enums import Category
from gradebook.gradebook import Gradebook


def build_course(course_name: str, credit_hours: int, weights: dict[Category, float]) -> Course:
    return Course(course_name=course_name, credit_hours=credit_hours, weights=weights)


def test_calculate_gpa_for_one_course_returns_exact_four_point_zero() -> None:
    gradebook = Gradebook()
    gradebook.add_student("S200", "Single Course Student")

    course = build_course(
        course_name="English Literature",
        credit_hours=3,
        weights={Category.HOMEWORK: 0.4, Category.FINAL_EXAM: 0.6},
    )
    course.add_assignment(
        Assignment(
            name="Essay",
            points_earned=46.0,
            points_possible=50.0,
            category=Category.HOMEWORK,
        )
    )
    course.add_assignment(
        Assignment(
            name="Final Exam",
            points_earned=92.0,
            points_possible=100.0,
            category=Category.FINAL_EXAM,
        )
    )

    gradebook.enroll_in_course("S200", course)

    assert gradebook.calculate_gpa("S200") == pytest.approx(4.0)


def test_calculate_gpa_across_multiple_courses_uses_credit_hour_weighting() -> None:
    gradebook = Gradebook()
    gradebook.add_student("S201", "Weighted GPA Student")

    a_course = build_course(
        course_name="Biology",
        credit_hours=3,
        weights={Category.HOMEWORK: 0.3, Category.MIDTERM: 0.3, Category.FINAL_EXAM: 0.4},
    )
    a_course.add_assignment(
        Assignment(
            name="Lab Work",
            points_earned=45.0,
            points_possible=50.0,
            category=Category.HOMEWORK,
        )
    )
    a_course.add_assignment(
        Assignment(
            name="Midterm",
            points_earned=84.0,
            points_possible=100.0,
            category=Category.MIDTERM,
        )
    )
    a_course.add_assignment(
        Assignment(
            name="Final Exam",
            points_earned=97.0,
            points_possible=100.0,
            category=Category.FINAL_EXAM,
        )
    )

    b_course = build_course(
        course_name="Music Theory",
        credit_hours=1,
        weights={Category.HOMEWORK: 0.5, Category.FINAL_EXAM: 0.5},
    )
    b_course.add_assignment(
        Assignment(
            name="Composition",
            points_earned=17.0,
            points_possible=20.0,
            category=Category.HOMEWORK,
        )
    )
    b_course.add_assignment(
        Assignment(
            name="Final Exam",
            points_earned=80.0,
            points_possible=100.0,
            category=Category.FINAL_EXAM,
        )
    )

    gradebook.enroll_in_course("S201", a_course)
    gradebook.enroll_in_course("S201", b_course)

    assert gradebook.calculate_gpa("S201") == pytest.approx(3.75)


def test_calculate_gpa_with_mixed_letter_grades_returns_expected_weighted_average() -> None:
    gradebook = Gradebook()
    gradebook.add_student("S202", "Mixed Letter Student")

    a_course = build_course(
        course_name="Calculus",
        credit_hours=4,
        weights={Category.HOMEWORK: 0.4, Category.FINAL_EXAM: 0.6},
    )
    a_course.add_assignment(
        Assignment(
            name="Problem Set",
            points_earned=36.0,
            points_possible=40.0,
            category=Category.HOMEWORK,
        )
    )
    a_course.add_assignment(
        Assignment(
            name="Final Exam",
            points_earned=91.0,
            points_possible=100.0,
            category=Category.FINAL_EXAM,
        )
    )

    b_course = build_course(
        course_name="History",
        credit_hours=3,
        weights={Category.HOMEWORK: 0.5, Category.FINAL_EXAM: 0.5},
    )
    b_course.add_assignment(
        Assignment(
            name="Project",
            points_earned=43.0,
            points_possible=50.0,
            category=Category.HOMEWORK,
        )
    )
    b_course.add_assignment(
        Assignment(
            name="Final Exam",
            points_earned=82.0,
            points_possible=100.0,
            category=Category.FINAL_EXAM,
        )
    )

    c_course = build_course(
        course_name="Art",
        credit_hours=1,
        weights={Category.HOMEWORK: 0.5, Category.FINAL_EXAM: 0.5},
    )
    c_course.add_assignment(
        Assignment(
            name="Sketchbook",
            points_earned=14.0,
            points_possible=20.0,
            category=Category.HOMEWORK,
        )
    )
    c_course.add_assignment(
        Assignment(
            name="Final Exam",
            points_earned=72.0,
            points_possible=100.0,
            category=Category.FINAL_EXAM,
        )
    )

    gradebook.enroll_in_course("S202", a_course)
    gradebook.enroll_in_course("S202", b_course)
    gradebook.enroll_in_course("S202", c_course)

    assert gradebook.calculate_gpa("S202") == pytest.approx(3.375)


def test_calculate_gpa_returns_zero_when_student_has_no_courses() -> None:
    gradebook = Gradebook()
    gradebook.add_student("S203", "No Course Student")

    assert gradebook.calculate_gpa("S203") == pytest.approx(0.0)


def test_transcript_formats_gpa_to_two_decimal_places() -> None:
    gradebook = Gradebook()
    gradebook.add_student("S204", "Formatting Student")

    course = build_course(
        course_name="Psychology",
        credit_hours=2,
        weights={Category.HOMEWORK: 0.4, Category.FINAL_EXAM: 0.6},
    )
    course.add_assignment(
        Assignment(
            name="Reflection",
            points_earned=18.0,
            points_possible=20.0,
            category=Category.HOMEWORK,
        )
    )
    course.add_assignment(
        Assignment(
            name="Final Exam",
            points_earned=84.0,
            points_possible=100.0,
            category=Category.FINAL_EXAM,
        )
    )

    gradebook.enroll_in_course("S204", course)

    extra_course = build_course(
        course_name="Sociology",
        credit_hours=1,
        weights={Category.HOMEWORK: 0.5, Category.FINAL_EXAM: 0.5},
    )
    extra_course.add_assignment(
        Assignment(
            name="Research Paper",
            points_earned=19.0,
            points_possible=20.0,
            category=Category.HOMEWORK,
        )
    )
    extra_course.add_assignment(
        Assignment(
            name="Final Exam",
            points_earned=95.0,
            points_possible=100.0,
            category=Category.FINAL_EXAM,
        )
    )

    gradebook.enroll_in_course("S204", extra_course)

    transcript = gradebook.generate_transcript("S204")

    assert "GPA: 3.33 / 4.00" in transcript
