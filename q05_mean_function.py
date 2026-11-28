# Assignment-9 | Q5: Function to calculate Mean

def calculate_mean(data):
    if len(data) == 0:
        raise ValueError("Cannot calculate mean of an empty list")
    return sum(data) / len(data)


marks = [45, 78, 12, 90, 33, 67]
print("Data:", marks)
print("Mean:", calculate_mean(marks))

print("Mean of [10, 20, 30]:", calculate_mean([10, 20, 30]))

try:
    calculate_mean([])
except ValueError as e:
    print("Error:", e)
