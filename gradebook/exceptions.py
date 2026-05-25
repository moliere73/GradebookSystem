class GradebookError(Exception):
    """Base exception for gradebook errors."""
    pass

class StudentNotFoundError(GradebookError):
    """Raised when a student is not found in the gradebook."""
    pass

class DuplicateStudentError(GradebookError):
    """Raised when attempting to add a student with an existing ID."""
    pass

class CourseNotFoundError(GradebookError):
    """Raised when a course is not found for a student."""
    pass

class DuplicateCourseError(GradebookError):
    """Raised when attempting to enroll a student in a course they are already enrolled in."""
    pass

class InvalidAssignmentError(GradebookError):
    """Raised when an assignment has invalid data (e.g., negative points)."""
    pass

class InvalidCategoryError(GradebookError):
    """Raised when an invalid category is used for an assignment or weight."""
    pass

class EmptyCategoryError(GradebookError):
    """Raised when calculating averages for a category with no assignments."""
    pass

class InvalidGradeCalculationError(GradebookError):
    """Raised when a calculated grade is invalid (e.g., negative or over 100)."""
    pass

class InvalidPointsError(GradebookError):
    """Raised when points earned or possible are invalid."""
    pass

class InvalidCreditHoursError(GradebookError):
    """Raised when credit hours for a course are invalid."""
    pass