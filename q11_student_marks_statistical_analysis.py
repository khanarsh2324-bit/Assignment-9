# Assignment-9 | Q11: Mini Project - "Student Marks Statistical Analysis"

import math

PASS_MARKS = 40


# ---------------- Statistical functions ----------------
def calculate_total(data):
    return sum(data)


def calculate_mean(data):
    return sum(data) / len(data)


def calculate_median(data):
    ordered = sorted(data)
    n = len(ordered)
    mid = n // 2
    if n % 2 == 1:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2


def calculate_variance(data):
    # Population variance
    mean = calculate_mean(data)
    return sum((x - mean) ** 2 for x in data) / len(data)


def calculate_std_dev(data):
    return math.sqrt(calculate_variance(data))


def calculate_quartiles(data):
    ordered = sorted(data)
    n = len(ordered)
    if n == 1:
        return ordered[0], ordered[0], ordered[0]

    mid = n // 2
    lower_half = ordered[:mid]
    upper_half = ordered[mid + 1:] if n % 2 == 1 else ordered[mid:]
    return calculate_median(lower_half), calculate_median(ordered), calculate_median(upper_half)


def bubble_sort(data):
    arr = data.copy()
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


# ---------------- Input helpers ----------------
def read_number_of_students():
    while True:
        try:
            n = int(input("Enter number of students: "))
            if n >= 1:
                return n
            print("Please enter at least 1 student.")
        except ValueError:
            print("Invalid input! Enter a whole number.")


def read_mark(student_no):
    while True:
        try:
            mark = float(input(f"Enter marks of student {student_no} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input! Enter a number.")


# ---------------- Main program ----------------
def main():
    print("=" * 40)
    print("   STUDENT MARKS STATISTICAL ANALYSIS")
    print("=" * 40)

    # 1. Accept marks of students
    n = read_number_of_students()
    marks = [read_mark(i) for i in range(1, n + 1)]

    # 2. Display all marks
    print("\nAll marks:", marks)

    # 3. Total marks
    print("Total marks        :", calculate_total(marks))

    # 4. Average / mean
    print("Average (mean)     :", round(calculate_mean(marks), 2))

    # 5. Highest and lowest
    print("Highest marks      :", max(marks))
    print("Lowest marks       :", min(marks))

    # 6. Median
    print("Median             :", calculate_median(marks))

    # 7. Variance
    print("Variance           :", round(calculate_variance(marks), 2))

    # 8. Standard deviation
    print("Standard deviation :", round(calculate_std_dev(marks), 2))

    # 9. Quartiles
    q1, q2, q3 = calculate_quartiles(marks)
    print("Q1                 :", q1)
    print("Q2 (median)        :", q2)
    print("Q3                 :", q3)

    # 10. Passed and failed students (pass mark = 40)
    passed = sum(1 for m in marks if m >= PASS_MARKS)
    failed = len(marks) - passed
    print(f"Passed students    : {passed}  (marks >= {PASS_MARKS})")
    print("Failed students    :", failed)

    # 11. Sorted marks
    print("\nSorted marks (ascending) :", bubble_sort(marks))
    print("Sorted marks (descending):", bubble_sort(marks)[::-1])


main()
