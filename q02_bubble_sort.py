# Assignment-9 | Q2: Python program to implement Bubble Sort algorithm

def bubble_sort(arr, descending=False):
    data = arr.copy()          # do not change the original list
    n = len(data)

    for i in range(n - 1):
        swapped = False

        # After each pass, the largest (or smallest) element is at its final place
        for j in range(n - 1 - i):
            if descending:
                out_of_order = data[j] < data[j + 1]
            else:
                out_of_order = data[j] > data[j + 1]

            if out_of_order:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True

        print(f"Pass {i + 1}: {data}")

        # If nothing was swapped, the list is already sorted
        if not swapped:
            break

    return data


numbers = [64, 34, 25, 12, 22, 11, 90]
print("Original list:", numbers)

print("\nAscending order (step by step):")
result = bubble_sort(numbers)
print("Sorted list (ascending):", result)

print("\nDescending order (step by step):")
result = bubble_sort(numbers, descending=True)
print("Sorted list (descending):", result)
