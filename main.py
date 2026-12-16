import pandas as pd
import matplotlib.pyplot as plt
students = pd.read_csv("students.csv")
students["Average"] = students[["Math", "English", "Science"]].mean(axis=1)
print("\nStudents Data:")
print(students)

students = students.sort_values(by="Average", ascending=False)
print("\nStudents Ranking:")
print(students[["Name", "Average"]])
students["Status"] = students["Average"].apply(
    lambda x: "Passed" if x >= 50 else "Failed"
)
print("\nPassed Students:")
print(students[students["Status"] == "Passed"])
print("\nFailed Students:")
print(students[students["Status"] == "Failed"])
status_counts = students["Status"].value_counts()
print("\nPassed and Failed Counts:")
print(status_counts)
status_percentage = students["Status"].value_counts(normalize=True) * 100
print("\nPass and Fail Percentages:")
print(status_percentage)
subject_averages = students[["Math", "English", "Science"]].mean()
print("\nAverage Grades by Subject:")
print(subject_averages)
print("\nSubject with highest average:")
print(subject_averages.idxmax())
print("\nSubject with lowest average:")
print(subject_averages.idxmin())
print("\nHighest Subject Average:")
print(subject_averages.max())
print("\nLowest Subject Average:")
print(subject_averages.min())
subjects = ["Math", "English", "Science"]
print("\nHighest Grades in Each Subject:")
print(students[subjects].max())
print("\nLowest Grade in Each Subject:")
print(students[subjects].min())
for subject in subjects:
    highest_student = students.loc[
        students[subject].idxmax(), "Name"
    ]
    lowest_student = students.loc[
        students[subject].idxmin(), "Name"
    ]
    print(f"\n{subject} - Highest: {highest_student}")
    print(f"{subject} - Lowest: {lowest_student}")
students["Grade Category"] = pd.cut(
    students["Average"],
    bins=[0, 50, 70, 80, 90, 101],
    right=False,
    labels=[
        "0-49",
        "50-69",
        "70-79",
        "80-89",
        "90-100"
    ]
)
print("\nStudents Grade Categories:")
print(students[["Name", "Average", "Grade Category"]])
grade_counts = students["Grade Category"].value_counts(
    sort=False
)
print("\nGrade Distribution:")
print(grade_counts)

plt.figure()
status_percentage.plot(kind="pie", autopct="%1.1f%%")
plt.title("Pass and Fail Percentage")
plt.ylabel("")
plt.figure()
subject_averages.plot(kind="bar")
plt.title("Average Grades by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Grade")
students.plot(x="Name", y="Average", kind="bar")
plt.title("Students Average")
plt.xlabel("Student Name")
plt.ylabel("Average")
plt.figure()
grade_counts.plot(kind="bar")
plt.title("Grade Distribution")
plt.xlabel("Grade Category")
plt.ylabel("Number of Students")
plt.show()