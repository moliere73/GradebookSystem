from dataclasses import dataclass

from gradebook.enums import Category


@dataclass
class Assignment:
    """Represents a single assignment with earned and possible points.

    Attributes:
        name: The assignment name.
        points_earned: Points earned on the assignment.
        points_possible: Maximum points possible for the assignment.
        category: The category of the assignment (e.g., homework, quiz).

    Raises:
        ValueError: If points_possible is not greater than 0.
    """

    name: str
    points_earned: float
    points_possible: float
    category: Category

    def __post_init__(self) -> None:
        """Validate assignment score values.

        Raises:
            ValueError: If points_possible <= 0 or points_earned is invalid.
        """
        if self.points_possible <= 0:
            raise ValueError("points_possible must be greater than 0")

        if self.points_earned < 0:
            raise ValueError("points_earned cannot be negative")

        if self.points_earned > self.points_possible:
            raise ValueError("points_earned cannot exceed points_possible")

