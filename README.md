# Student Performance Analyzer

## Description

A Python project that analyzes student performance using Pandas and creates visualizations using Matplotlib.

## Features

- Read student data from a CSV file.
- Calculate each student's average grade.
- Rank students by their average.
- Identify passed and failed students.
- Calculate pass and fail percentages.
- Calculate average grades for each subject.
- Find the highest and lowest grades in each subject.
- Categorize students based on their average grades.
- Display four charts to visualize student performance.

## Technologies Used

- Python
- Pandas
- Matplotlib
- CSV

## Project Structure

```text
StudentPerformanceAnalyzer/
│
├── main.py
├── students.csv
└── README.md
```

## Installation

Install the required libraries:

```bash
uv pip install pandas matplotlib
```

## How to Run

Run the program using:

```bash
uv run python main.py
```

## Data Format

The `students.csv` file contains student names and grades in three subjects:

- Math
- English
- Science

## Charts

The project generates four charts:

1. Pass and Fail Percentage
2. Average Grades by Subject
3. Students Average
4. Grade Distribution
5.