
import matplotlib.pyplot as plt
import numpy as np

# ==================== DATASET CREATION ====================

marks = np.random.randint(0, 100, (10, 5))
id = np.arange(101, 111)

subject = np.array(['Maths', 'Physics', 'Chemistry', 'CS', 'English'])

Total_marks = np.sum(marks, axis=1)
Avg_marks = np.average(marks, axis=1)
Highest_marks = np.max(marks, axis=1)
lowest_marks = np.min(marks, axis=1)

per = np.array([total / 500 * 100 for total in Total_marks])

sub_avg = np.average(marks, axis=0)

grade = np.where(Avg_marks >= 90, "A",
        np.where(Avg_marks >= 80, "B",
        np.where(Avg_marks >= 70, "C",
        np.where(Avg_marks >= 60, "D", "F"))))


# ==================== STUDENT DATABASE ====================

print("========== STUDENTS DATABASE ==========")

print("Total Students:", np.size(marks, axis=0))
print("Total Subjects:", np.size(subject))

print()
print("Subjects:", subject)

subjects = ["Maths", "Physics", "Chemistry", "CS", "English"]

print("\nMarks Dataset:\n")

# Print headings
print(f"{'ID':<8}", end="")

for sub in subjects:
    print(f"{sub:<12}", end="")

print()

# Print marks
for i in range(len(marks)):

    print(f"S{id[i]:<8}", end="")

    for j in range(5):
        print(f"{marks[i][j]:<12}", end="")

    print()


# ==================== ARRAY INFORMATION ====================

print("\n========== ARRAY INFORMATION ==========")

print("Dimension:", np.ndim(marks))
print("Shape:", np.shape(marks))
print("Total Elements:", np.size(marks))
print("Data type:", marks.dtype)
print("Item size:", marks.itemsize)


# ==================== STUDENT PERFORMANCE ====================

print("\n========== STUDENT PERFORMANCE ==========")

print(
    f"{'Students':<12}"
    f"{'Total':<10}"
    f"{'Average':<10}"
    f"{'Highest':<10}"
    f"{'Lowest':<10}"
    f"{'Grade':<10}"
)

for i in range(len(marks)):

    print(f"S{id[i]:<11}", end="")
    print(f"{Total_marks[i]:<10}", end="")
    print(f"{Avg_marks[i]:<10.2f}", end="")
    print(f"{Highest_marks[i]:<10}", end="")
    print(f"{lowest_marks[i]:<10}", end="")
    print(f"{grade[i]:<10}")

print()

# Highest score
tempmax = np.max(Highest_marks)
maxarg = np.argmax(Highest_marks)

print("Highest Score:", tempmax)
print("Student ID:", id[maxarg])

# Lowest score
tempmin = np.min(lowest_marks)
minarg = np.argmin(lowest_marks)

print("Lowest Score:", tempmin)
print("Student ID:", id[minarg])

print("Class Average:", np.average(Avg_marks))


# ==================== SUBJECT ANALYSIS ====================

print("\n========== SUBJECT ANALYSIS ==========")

print(
    f"{'Subject':<15}"
    f"{'Average':<12}"
    f"{'Highest':<12}"
    f"{'Lowest':<12}"
)

for i in range(len(subject)):

    print(f"{subject[i]:<15}", end="")
    print(f"{sub_avg[i]:<12.2f}", end="")
    print(f"{np.max(marks, axis=0)[i]:<12}", end="")
    print(f"{np.min(marks, axis=0)[i]:<12}")

avg_arg = np.argmax(sub_avg)

print("Best Subject:", subject[avg_arg])

l_arg = np.argmin(sub_avg)

print("Weakest Subject:", subject[l_arg])

Std_marks = np.std(marks, axis=0)

cnst_sub = np.argmin(Std_marks)

print("Most Consistent Subject:", subject[cnst_sub])


# ==================== STUDENT FILTERING ====================

print("\n========== STUDENT FILTERING ==========")

# Students with average >= 60

idx = np.where(Avg_marks >= 60)

a = id[idx]
b = Avg_marks[idx]

print("\nStudents with Average >= 60:")

for i in range(len(a)):

    print(f"{a[i]} : {b[i]:.2f}")


# Students with Mathematics marks >= 80

Math_marks = marks[:, 0]

idxx = np.where(Math_marks >= 80)

c = id[idxx]
d = Math_marks[idxx]

print("\nStudents with Mathematics >= 80:")

for i in range(len(c)):

    print(f"{c[i]} : {d[i]}")


# Subject marks <= 40

print("\nStudents with Subject Marks <= 40:")

row, col = np.where(marks <= 40)

for i, j in zip(row, col):

    print(f"S{id[i]} : {subject[j]} = {marks[i, j]}")


# Top 3 students based on highest subject marks

idx = np.argsort(Highest_marks)[::-1][:3]

print("\nTop 3 Students:")

for i in idx:

    print(f"S{id[i]} : {Highest_marks[i]}")


# ==================== ADVANCED ANALYSIS ====================

print("\n========== ADVANCED ANALYSIS ==========")

# Subject-wise class average

class_average = np.average(marks, axis=0)

# Difference from subject average

class_diff = marks - class_average

# Maximum and minimum marks in each subject

marks_max = np.max(marks, axis=0)
marks_min = np.min(marks, axis=0)

# Min-Max Normalization

denominator = marks_max - marks_min
denominator[denominator == 0] = 1

Normalized_marks = (marks - marks_min) / denominator

# Weighted subject scores

weighted_sub = np.array([0.25, 0.20, 0.15, 0.30, 0.10])

weighted_score = np.dot(marks, weighted_sub)

# Most consistent student

std_marks = np.std(Normalized_marks, axis=1)

min_std = np.min(std_marks)

idz = np.argmin(std_marks)

print("Subject Averages:", class_average)

print("\nOriginal Marks:\n", marks)

print("\nNormalized Marks:\n", np.round(Normalized_marks, 2))

print("\nWeighted Scores:\n", np.round(weighted_score, 2))

print("\nMost Consistent Student:", id[idz])


# ==================== DATA VISUALIZATION ====================

x = id
y = Avg_marks

plt.figure(figsize=(10, 5))

plt.bar(x, y, width=0.6)

plt.xlabel("Student ID")
plt.ylabel("Average Marks")
plt.title("Student Performance")

plt.xticks(id)
plt.ylim(0, 100)

plt.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.show()
