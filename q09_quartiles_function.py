# Assignment-9 | Q9: Function to calculate Quartiles (Q1, Q2, Q3)
#
# Method used:
#   Q2 = median of the whole data
#   Q1 = median of the lower half
#   Q3 = median of the upper half
# (if the number of values is odd, the middle value is left out of both halves)

def calculate_median(data):
    # 'data' must already be sorted
    n = len(data)
    mid = n // 2
    if n % 2 == 1:
        return data[mid]
    return (data[mid - 1] + data[mid]) / 2


def calculate_quartiles(data):
    n = len(data)
    if n == 0:
        raise ValueError("Cannot calculate quartiles of an empty list")

    ordered = sorted(data)
    if n == 1:
        return ordered[0], ordered[0], ordered[0]

    mid = n // 2
    lower_half = ordered[:mid]
    if n % 2 == 1:
        upper_half = ordered[mid + 1:]
    else:
        upper_half = ordered[mid:]

    q1 = calculate_median(lower_half)
    q2 = calculate_median(ordered)
    q3 = calculate_median(upper_half)
    return q1, q2, q3


data = [7, 15, 36, 39, 40, 41]
q1, q2, q3 = calculate_quartiles(data)
print("Data:", data)
print("Q1 =", q1)
print("Q2 =", q2)
print("Q3 =", q3)

data = [1, 2, 3, 4, 5, 6, 7, 8, 9]
q1, q2, q3 = calculate_quartiles(data)
print("\nData:", data)
print("Q1 =", q1)
print("Q2 =", q2)
print("Q3 =", q3)
print("Interquartile range (Q3 - Q1) =", q3 - q1)

try:
    calculate_quartiles([])
except ValueError as e:
    print("\nError:", e)
