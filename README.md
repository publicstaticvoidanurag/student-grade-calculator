# Student Grade Calculator

A simple Python program that calculates a student's total marks, average percentage, and grade based on marks in three subjects: Math, Science, and English.

## Features

- Accepts marks for Math, Science, and English
- Calculates total marks out of 300
- Calculates average percentage
- Assigns a grade based on the average
- Validates marks to ensure they are between 0 and 100
- Displays an error message for invalid marks

## Grading System

| Average Percentage | Grade |
|---|---|
| 90% and above | A |
| 80% – 89.99% | B |
| 70% – 79.99% | C |
| 60% – 69.99% | D |
| Below 60% | F |

## Concepts Used

- Variables
- User input (`input()`)
- Type conversion (`float()`)
- Arithmetic operations
- Conditional statements (`if-elif-else`)
- Input validation
- f-strings

## How to Run

1. Make sure you have **Python 3** installed on your system.
2. Clone this repository or download `StudentGradeCalculator.py`.

```bash
git clone https://github.com/publicstaticvoidanurag/student-grade-calculator.git
cd student-grade-calculator
```

3. Run the Python script:

```bash
python StudentGradeCalculator.py
```

## Example Usage

```text
Enter Math marks (0-100): 90
Enter Science marks (0-100): 85
Enter English marks (0-100): 95

Total Marks: 270.0/300
Average: 90.00%
The grade of the student is: A
```

## Notes

- Marks must be between 0 and 100 for each subject.
- The program calculates the average of three subjects.
- The program displays an error message if marks are outside the valid range.
- Marks must be entered as valid numbers.

## Future Improvements

- [ ] Add error handling (`try-except`) for non-numeric inputs.
- [ ] Allow users to calculate grades for more subjects.
- [ ] Add support for multiple students.
- [ ] Improve the user interface.

## Author

Anurag Kumar

GitHub: [@publicstaticvoidanurag](https://github.com/publicstaticvoidanurag)
