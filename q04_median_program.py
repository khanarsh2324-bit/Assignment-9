# Assignment-9 | Q4: Python program to compute Median

numbers = [12, 7, 3, 9, 15, 1, 8]
print("Numbers:", numbers)

# Step 1: sort the numbers
data = sorted(numbers)
print("Sorted :", data)

# Step 2: pick the middle value
n = len(data)
mid = n // 2

if n % 2 == 1:
    # Odd count -> the middle element
    median = data[mid]
else:
    # Even count -> average of the two middle elements
    median = (data[mid - 1] + data[mid]) / 2

print("Median :", median)

# Example with an even number of values
numbers2 = [10, 20, 30, 40]
data2 = sorted(numbers2)
mid2 = len(data2) // 2
median2 = (data2[mid2 - 1] + data2[mid2]) / 2
print("\nNumbers:", numbers2)
print("Median :", median2)
