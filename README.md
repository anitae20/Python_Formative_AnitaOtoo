# Python_Formative_AnitaOtoo
 # Student Grade Tracker

## Project Overview

The Student Grade Tracker is a Python command-line program that helps a student record and manage their homework and exam results.

When the program starts, the user is shown a menu with different options. The user can choose to add a homework assignment, add an exam, list all assignments, filter assignments, view a grade summary, or exit the program.

The program asks the user to enter information such as the subject, assignment title, score, maximum score, and due date. This information is used to create an assignment object and is stored in a list inside the `GradeTracker` class.

The program uses a parent `Assignment` class and two child classes, `Homework` and `Exam`. This allows homework and exams to share common information while still being treated as different types of assignments.

When the user chooses to list assignments, the program goes through the list and displays the information for each assignment.

The filter option allows the user to find assignments by subject, type, or month. The program uses string methods such as `lower()` and `startswith()` to help with filtering.

The summary option calculates the total score, total maximum score, overall percentage, subject percentages, and identifies the highest and lowest scoring assignments.

The program continues showing the menu using a `while` loop until the user chooses option `0` to exit.

## Features

The program allows the user to:
- Add homework assignments
- Add exam assignments
- List all assignments
- Filter assignments by subject
- Filter assignments by type
- Filter assignments by month
- Calculate the overall percentage
- Calculate the percentage for each subject
- Display the highest-scoring assignment
- Display the lowest-scoring assignment
- Validate user input

## Project Structure made up of three different files making use of modality

### `assignment.py`

Contains the `Assignment` parent class and the `Homework` and `Exam` child classes.

Inheritance and `super()` are used so that the child classes can use the common information from the parent class.

### `grade_tracker.py`

Contains the `GradeTracker` class.

This file is responsible for storing assignments, displaying assignments, filtering assignments, and calculating the grade summary.

### `main.py`

Contains the main menu and controls the interaction between the user and the program.

It collects the user's input and creates the appropriate homework or exam object.

## How to Run the Program

1. Make sure Python is installed on your computer.
2. Open the project folder in VS Code or a terminal.
3. Make sure `main.py`, `assignment.py`, and `grade_tracker.py` are in the same folder.
4. Open the terminal in the project folder.
5. Run the program using:

```text
python main.py
make sure to run from main.py
