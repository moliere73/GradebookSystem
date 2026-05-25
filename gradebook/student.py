# holds courses
'''
Fields:
student_id: str
name: str
courses: dict[str, Course] 

enroll in course, retrieve course 

Structure:
Student
    course{}
    enroll_course()
    get_course()

create a student class for a gradebook system
store courses in a dictionary with course name as key (course name -> Course)
implement enroll_course(course)
implement get_course(course_name)
use type hints and defensive checks
'''

from gradebook.course import Course


class Student:
    """Represents a student enrolled in one or more courses.

    Attributes:
        student_id: Unique identifier for the student.
        name: Full name of the student.
        courses: Dictionary mapping course names to Course objects.
    """

    def __init__(self, student_id: str, name: str) -> None:
        """Initialize a student.

        Args:
            student_id: Unique student identifier.
            name: Student's full name.
        """
        self.student_id = student_id
        self.name = name
        self.courses: dict[str, Course] = {}

    def enroll_course(self, course: Course) -> None:
        """Enroll the student in a course.

        Args:
            course: The course to enroll in.

        Raises:
            ValueError: If the student is already enrolled in a course with the
                same name.
        """
        if not course or not isinstance(course, Course):
            raise ValueError("Invalid course object")

        if course.course_name in self.courses:
            raise ValueError(
                f"Student is already enrolled in {course.course_name}"
            )

        self.courses[course.course_name] = course

    def get_course(self, course_name: str) -> Course | None:
        """Retrieve a course by name.

        Args:
            course_name: The name of the course to retrieve.

        Returns:
            The Course object if found, otherwise None.
        """
        if not course_name or not isinstance(course_name, str):
            return None

        return self.courses.get(course_name)

