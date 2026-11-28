# Assignment-9 | Q3: Use Python built-in sorted() function

# sorted() returns a NEW sorted list and keeps the original unchanged
marks = [45, 78, 12, 90, 33, 67]
print("Original list  :", marks)
print("Ascending      :", sorted(marks))
print("Descending     :", sorted(marks, reverse=True))
print("Original again :", marks)

# sorted() works on any iterable (tuple, set, string, dictionary keys ...)
print("\nSorted tuple   :", sorted((5, 2, 9, 1)))
print("Sorted string  :", sorted("python"))
print("Sorted words   :", sorted(["banana", "apple", "cherry"]))

# Sorting with a key function
words = ["python", "is", "easy", "and", "powerful"]
print("\nSorted by length:", sorted(words, key=len))

students = [("Rahul", 85), ("Neha", 92), ("Amit", 78)]
print("Sorted by marks :", sorted(students, key=lambda s: s[1]))
print("Top scorer first:", sorted(students, key=lambda s: s[1], reverse=True))
