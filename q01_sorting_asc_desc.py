# Assignment-9 | Q1: Python program to perform sorting (Ascending & Descending)

marks = [45, 78, 12, 90, 33, 67]
print("Original list  :", marks)

# Ascending order (list.sort() sorts the list in place, so we sort a copy)
ascending = marks.copy()
ascending.sort()
print("Ascending order :", ascending)

# Descending order (reverse=True)
descending = marks.copy()
descending.sort(reverse=True)
print("Descending order:", descending)

# The original list is unchanged because we sorted copies
print("Original again  :", marks)
