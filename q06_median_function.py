# Assignment-9 | Q6: Function to calculate Median

def calculate_median(data):
    if len(data) == 0:
        raise ValueError("Cannot calculate median of an empty list")

    ordered = sorted(data)      # sort a copy, original list stays unchanged
    n = len(ordered)
    mid = n // 2

    if n % 2 == 1:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2


print("Median of [7, 1, 3, 9, 5]    :", calculate_median([7, 1, 3, 9, 5]))
print("Median of [10, 20, 30, 40]   :", calculate_median([10, 20, 30, 40]))

marks = [45, 78, 12, 90, 33, 67]
print("Median of", marks, ":", calculate_median(marks))

try:
    calculate_median([])
except ValueError as e:
    print("Error:", e)
