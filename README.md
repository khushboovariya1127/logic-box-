# logic-box-
# Student Data Organizer

## Overview

Student Data Organizer is a menu-driven Python application that demonstrates the use of functions, loops, conditional statements, input validation, and error handling. The program allows users to generate a right-angled triangle pattern and analyze a range of numbers.

## Features

### 1. Pattern Generation

* Generates a right-angled triangle using nested loops.
* Allows the user to specify the number of rows.
* Validates input to ensure the row count is a positive integer.

### 2. Number Analysis

* Accepts a starting and ending value from the user.
* Displays:

  * Odd numbers within the range.
  * Even numbers within the range.
  * Sum of all numbers in the range.
* Validates that the ending value is greater than the starting value.

### 3. Exit Program

* Safely terminates the application.
* Displays a thank-you message before exiting.

## Program Structure

### Functions

* `generate_triangle()` – Generates and displays a right-angled triangle pattern.
* `analyze_numbers()` – Performs number analysis on a specified range.
* `display_menu()` – Displays the program menu.
* `main()` – Controls the program flow and user interaction.

## Input Validation

The program includes error handling for:

* Non-integer inputs.
* Negative or zero row values.
* Invalid menu selections.
* End range values that are less than or equal to the start value.

## Requirements

* Python 3.x

## How to Run

1. Save the Python file as `logic box.py` or `student_data_organizer.py`.
2. Open a terminal or command prompt.
3. Navigate to the project directory.
4. Run the program:

```bash
python "logic box.py"
```

## Sample Menu

```text
===== Student Data Organizer =====
1. Generate Right-Angled Triangle Pattern
2. Analyze a Range of Numbers
3. Exit
```

## Example Triangle Output

```text
*
* *
* * *
* * * *
* * * * *
```

## Learning Objectives

This project demonstrates:

* Menu-driven programming
* Functions and modular design
* Nested loops
* Lists
* Input validation
* Exception handling (`try-except`)
* Conditional statements

## Author

Student Data Organizer Project
