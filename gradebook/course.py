'''
# grading logic + weighted categories
create a Course class for a gradebook system
requirements:
store assignments list
store category weights disctionary
implement get_category_average(category)
implement get_course_grade()
skip empty categories in final grade 
implement get_letter_grade() 
return numeric grade as percentage(0-100)
course_name: str 
credit_hours: int
weights: dict[Category, float]
assignments: list[Assignment]
1. add assignments
2. compute category average
3. compute final grade 
4. convert to letter grade 
course
    assignments[]
    weights{}
    add_assignment()
    get_category_average()
        sum(points_earned) / sum(points_possible)
    get_course_grade()
    get_letter_grade()
'''
from gradebook.assignment import Assignment
from gradebook.enums import Category, LetterGrade


class Course:
    """Manages a course with assignments and weighted category grading.

    Attributes:
        course_name: The name of the course.
        credit_hours: Number of credit hours for the course.
        weights: Dictionary mapping categories to their weight in the final grade.
        assignments: List of assignments in the course.
    """

    def __init__(
        self,
        course_name: str,
        credit_hours: int,
        weights: dict[Category, float],
    ) -> None:
        """Initialize a course.

        Args:
            course_name: Name of the course.
            credit_hours: Number of credit hours.
            weights: Mapping of categories to their weights. Weights should sum to 1.0.
        """
        self.course_name = course_name
        self.credit_hours = credit_hours
        self.weights = weights
        self.assignments: list[Assignment] = []

    def add_assignment(self, assignment: Assignment) -> None:
        """Add an assignment to the course.

        Args:
            assignment: The assignment to add.
        """
        self.assignments.append(assignment)

    def get_category_average(self, category: Category) -> float:
        """Calculate the average for a specific category.

        Args:
            category: The category to calculate average for.

        Returns:
            The average as a percentage (0-100). Returns 0 if no assignments exist
            in the category.
        """
        category_assignments = [
            a for a in self.assignments if a.category == category
        ]

        if not category_assignments:
            return 0.0

        total_earned = sum(a.points_earned for a in category_assignments)
        total_possible = sum(a.points_possible for a in category_assignments)

        if total_possible == 0:
            return 0.0

        return (total_earned / total_possible) * 100

    def get_course_grade(self) -> float:
        """Calculate the weighted course grade.

        Skips categories with no assignments when computing the final grade.
        Categories with assignments but a zero average still contribute as 0.

        Returns:
            The course grade as a percentage (0-100).
        """
        weighted_sum = 0.0
        weight_sum = 0.0

        for category, weight in self.weights.items():
            category_assignments = [
                a for a in self.assignments if a.category == category
            ]

            # Ignore empty categories entirely.
            if not category_assignments:
                continue

            category_avg = self.get_category_average(category)
            weighted_sum += category_avg * weight
            weight_sum += weight

        if weight_sum == 0:
            return 0.0

        return weighted_sum / weight_sum

    def get_letter_grade(self) -> LetterGrade:
        """Convert numeric course grade to letter grade.

        Grade scale:
            A: 90-100
            B: 80-89
            C: 70-79
            D: 60-69
            F: 0-59

        Returns:
            The letter grade.
        """
        grade = self.get_course_grade()

        if grade >= 90:
            return LetterGrade.A
        elif grade >= 80:
            return LetterGrade.B
        elif grade >= 70:
            return LetterGrade.C
        elif grade >= 60:
            return LetterGrade.D
        else:
            return LetterGrade.F
