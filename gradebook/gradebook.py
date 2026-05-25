'''
# system controller + GPA + transcripts
Fields: students: dict[str, Student]
add_student
enroll course
add assignment
compute GPA
generate transcript
Gradebook:
    students{}
    add_student()
    enroll_in_course()
    add_assignment()
    get_course_grade()
    calculate_gpa()
    generate_transcript()
'''
from gradebook.assignment import Assignment
from gradebook.course import Course
from gradebook.enums import LetterGrade
from gradebook.student import Student


class Gradebook:
    """Central gradebook system managing students, courses, and grades.

    Attributes:
        students: Dictionary mapping student IDs to Student objects.
    """

    def __init__(self) -> None:
        """Initialize an empty gradebook."""
        self.students: dict[str, Student] = {}

    def add_student(self, student_id: str, name: str) -> Student:
        """Add a new student to the gradebook.

        Args:
            student_id: Unique student identifier.
            name: Student's full name.

        Returns:
            The newly created Student object.

        Raises:
            ValueError: If student ID already exists.
        """
        if student_id in self.students:
            raise ValueError(f"Student with ID {student_id} already exists")

        student = Student(student_id, name)
        self.students[student_id] = student
        return student

    def enroll_in_course(self, student_id: str, course: Course) -> None:
        """Enroll a student in a course.

        Args:
            student_id: The student's ID.
            course: The course to enroll in.

        Raises:
            ValueError: If student not found.
        """
        student = self.students.get(student_id)
        if not student:
            raise ValueError(f"Student with ID {student_id} not found")

        student.enroll_course(course)

    def add_assignment(
        self, student_id: str, course_name: str, assignment: Assignment
    ) -> None:
        """Add an assignment to a student's course.

        Args:
            student_id: The student's ID.
            course_name: The name of the course.
            assignment: The assignment to add.

        Raises:
            ValueError: If student or course not found.
        """
        student = self.students.get(student_id)
        if not student:
            raise ValueError(f"Student with ID {student_id} not found")

        course = student.get_course(course_name)
        if not course:
            raise ValueError(
                f"Student {student_id} is not enrolled in {course_name}"
            )

        course.add_assignment(assignment)

    def get_course_grade(self, student_id: str, course_name: str) -> LetterGrade:
        """Get the letter grade for a student in a specific course.

        Args:
            student_id: The student's ID.
            course_name: The name of the course.

        Returns:
            The letter grade for the course.

        Raises:
            ValueError: If student or course not found.
        """
        student = self.students.get(student_id)
        if not student:
            raise ValueError(f"Student with ID {student_id} not found")

        course = student.get_course(course_name)
        if not course:
            raise ValueError(
                f"Student {student_id} is not enrolled in {course_name}"
            )

        return course.get_letter_grade()

    # convert numeric course grades to letter grades
    # map letters to GPA values
    # weight by credit hours
    # handle division by zero safely

    def calculate_gpa(self, student_id: str) -> float:
        """Calculate GPA for a student using letter grades and credit hours.

        Grade scale: A=4.0, B=3.0, C=2.0, D=1.0, F=0.0

        Args:
            student_id: The student's ID.

        Returns:
            The calculated GPA (0.0-4.0).

        Raises:
            ValueError: If student not found.
        """
        student = self.students.get(student_id)
        if not student:
            raise ValueError(f"Student with ID {student_id} not found")

        if not student.courses:
            return 0.0

        grade_points = {
            LetterGrade.A: 4.0,
            LetterGrade.B: 3.0,
            LetterGrade.C: 2.0,
            LetterGrade.D: 1.0,
            LetterGrade.F: 0.0,
        }

        total_weighted_points = 0.0
        total_credit_hours = 0.0

        for course in student.courses.values():
            if course.credit_hours <= 0:
                continue

            letter_grade = course.get_letter_grade()
            grade_points_value = grade_points[letter_grade]
            total_weighted_points += grade_points_value * course.credit_hours
            total_credit_hours += course.credit_hours

        if total_credit_hours == 0:
            return 0.0

        return total_weighted_points / total_credit_hours

    # generate_transcript:
    # format all courses with numeric + letter grade
    # include GPA at the end
    # use f-strings formatting
    # ensure clean aligned output

    def generate_transcript(self, student_id: str) -> str:
        """Generate a transcript for a student.

        Args:
            student_id: The student's ID.

        Returns:
            A formatted transcript string with numeric and letter grades.

        Raises:
            ValueError: If student not found.
        """
        student = self.students.get(student_id)
        if not student:
            raise ValueError(f"Student with ID {student_id} not found")

        lines = [
            "=" * 75,
            f"TRANSCRIPT FOR {student.name} (ID: {student.student_id})",
            "=" * 75,
            "",
        ]

        if not student.courses:
            lines.append("No courses enrolled.")
            lines.append("")
        else:
            lines.append(
                f"{'Course Name':<25} {'Numeric':<12} {'Letter':<10} {'Credits':<10}"
            )
            lines.append("-" * 75)

            for course_name, course in student.courses.items():
                numeric_grade = course.get_course_grade()
                letter_grade = course.get_letter_grade()
                lines.append(
                    f"{course_name:<25} {numeric_grade:>7.2f}%   "
                    f"{letter_grade.value:<10} {course.credit_hours:<10}"
                )

            lines.append("-" * 75)
            lines.append("")

            try:
                gpa = self.calculate_gpa(student_id)
                lines.append(f"GPA: {gpa:.2f} / 4.00")
            except ValueError:
                lines.append("GPA: N/A")

        lines.append("=" * 75)
        return "\n".join(lines)

