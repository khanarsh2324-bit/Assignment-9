# Assignment-9 | Q7: Function to calculate Variance
#
# Population variance = sum((x - mean)^2) / n
# Sample variance     = sum((x - mean)^2) / (n - 1)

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


marks = [45, 78, 12, 90, 33, 67]
print("Data               :", marks)
print("Population variance:", round(calculate_variance(marks), 2))
print("Sample variance    :", round(calculate_variance(marks, sample=True), 2))

try:
    calculate_variance([])
except ValueError as e:
    print("Error:", e)
