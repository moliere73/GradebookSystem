Gradebook system
# Overview
A simple gradebook system that tracks assignments, computes weighted course grades, and calculates GPA based on credit hours
# Components:
- Assignment: stores score (earned/possible) and category
- CourseL calculates weighted final grade from categories
- Student: holds multiple courses
- GradeBook: manages students, courses, GPA, transcripts
# Grading
## Categores
Homework 20%  | Quizzes 20% | Midterm 25% | Final 35%
Final Grade: average of category scores weighted by category weights (0-100 sclae), 
Empty Categories are ignored.
## Letter Grades: 
A (90-100), B (80-89), C (70-79), D (60-69), F (below 60)
## GPA:
A=4.0, B=3.0, C=2.0, D=1.0, F=0.0
GPA = weighted by credit hours

# Features
- Multiple students and courses
- Multiple assignments per category
- GPA calculation
- Transcript generation
- Basic error handling for invalid inputs

## Run
python main.py

## Tests
pytest tests/
