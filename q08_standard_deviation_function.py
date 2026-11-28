# Assignment-9 | Q8: Function to calculate Standard Deviation
#
# Standard deviation = square root of variance

import math


def calculate_mean(data):
    return sum(data) / len(data)


def calculate_variance(data, sample=False):
    n = len(data)
    if n == 0:
        raise ValueError("Cannot calculate variance of an empty list")
    if sample and n < 2:
        raise ValueError("Sample variance needs at least 2 values")

    mean = calculate_mean(data)
    squared_diff_sum = sum((x - mean) ** 2 for x in data)

    if sample:
        return squared_diff_sum / (n - 1)
    return squared_diff_sum / n


def calculate_std_dev(data, sample=False):
    return math.sqrt(calculate_variance(data, sample))


marks = [45, 78, 12, 90, 33, 67]
print("Data                     :", marks)
print("Population std deviation :", round(calculate_std_dev(marks), 2))
print("Sample std deviation     :", round(calculate_std_dev(marks, sample=True), 2))

try:
    calculate_std_dev([])
except ValueError as e:
    print("Error:", e)
