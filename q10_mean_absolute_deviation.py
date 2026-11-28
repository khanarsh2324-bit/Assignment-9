# Assignment-9 | Q10: Function to calculate Mean Absolute Deviation (MAD)
#
# MAD = sum(|x - mean|) / n

def calculate_mean(data):
    return sum(data) / len(data)


def calculate_mad(data):
    if len(data) == 0:
        raise ValueError("Cannot calculate MAD of an empty list")

    mean = calculate_mean(data)
    total_deviation = sum(abs(x - mean) for x in data)
    return total_deviation / len(data)


marks = [45, 78, 12, 90, 33, 67]
print("Data  :", marks)
print("Mean  :", round(calculate_mean(marks), 2))
print("MAD   :", round(calculate_mad(marks), 2))

print("\nMAD of [2, 4, 6, 8] :", calculate_mad([2, 4, 6, 8]))

try:
    calculate_mad([])
except ValueError as e:
    print("Error:", e)
