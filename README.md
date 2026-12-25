
# Student Record Management System

A Python command-line program for entering student details and looking up marks by name. Enter each student's roll number, class and marks for five subjects. The program calculates the total, average and percentage, then lets you search for one student.

## Quick start

You need Python 3.6 or later. The program uses only built-in Python features.

1. Save the Python code as `student_records.py`, or use your existing script's filename in the command below.
2. Open a terminal in the folder containing the script.
3. Run the command for your system.

| System | Command |
| --- | --- |
| Windows | `py student_records.py` |
| macOS or Linux | `python3 student_records.py` |

## Example run

Try searching for `VANSH` after entering the name as `Vansh`. The search ignores capitalisation and spaces at the beginning or end of the name.

```text
Enter number of students: 1
Enter student name: Vansh
Enter roll number: 21
Enter class: 11
Enter subject 1 marks: 85
Enter subject 2 marks: 90
Enter subject 3 marks: 78
Enter subject 4 marks: 92
Enter subject 5 marks: 80
Enter student name to search: VANSH

----- Student Details -----
Name : Vansh
Roll Number : 21
Class : 11
Marks : [85.0, 90.0, 78.0, 92.0, 80.0]
Total Marks : 425.0
Average Marks : 85.0
Percentage : 85.0
```

If the name doesn't match a record, the program prints `Student not found!`.

## How the dictionary works

The outer dictionary, `students`, uses the lowercase name as a key. Each key points to another dictionary containing the student's details. The five marks are stored together in a list.

For the example above, you can access individual values like this while the program is running.

```python
students["vansh"]["Name"]         # "Vansh"
students["vansh"]["Marks"][0]     # 85.0 (first subject)
students["vansh"]["Total Marks"]  # 425.0
```

## How marks are calculated

Each subject is worth 100 marks, so the maximum total is 500.

| Result | Calculation | Example |
| --- | --- | --- |
| Total marks | Sum of all five marks | 425 out of 500 |
| Average marks | Total ÷ 5 | 85 marks per subject |
| Percentage | (Total ÷ 500) × 100 | 85% |

The average and percentage have the same numerical value because every subject is marked out of 100.

## Current limitations

- Each run allows one search. Records are held in memory and disappear when the program exits.
- Entering the same name twice replaces the earlier record, even if the roll numbers differ.
- Use whole numbers for the student count and roll numbers. Marks can include decimals. The program accepts marks outside the 0–100 range and stops if a numeric prompt receives non-numeric text.
