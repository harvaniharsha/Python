# 1. Search in list
string_list = ["apple", "banana", "grape", "mango"]
search = input("Enter a string to search: ")
print("Found!" if search in string_list else "Not found.")

# 2. Palindrome check
s = input("Enter a string: ")
print("Palindrome" if s == s[::-1] else "Not a palindrome")

# 3. Reverse string
s = input("Enter a string: ")
print("Reversed string:", s[::-1])

# 4. Case conversion
s = input("Enter a string: ")
print("1. Upper case\n2. Lower case\n3. Swap case\n4. Title case")
choice = input("Choose option: ")
if choice == "1":
    print(s.upper())
elif choice == "2":
    print(s.lower())
elif choice == "3":
    print(s.swapcase())
elif choice == "4":
    print(s.title())

# 5. Alphabetical sort
str_list = []
while True:
    inp = input("Enter string (or 'done'): ")
    if inp.lower() == 'done':
        break
    str_list.append(inp)
print("Sorted list:", sorted(str_list))

# 6. Tuple modification (converted to list temporarily)
tup = (10, 20, 30, 40)
lst = list(tup)
lst.insert(2, 25)
tup = tuple(lst)
print("Modified tuple:", tup)

# 7. Dictionary operations
library = {"Bookid": "B101", "Title": "Python 101", "Author": "John", "Price": 399, "Publisher": "XYZ Press"}
print(library)
print("Author:", library["Author"])
print("Bookid:", library["Bookid"])
print("Length:", len(library))
library["Price"] = 450
library["Year"] = 2024
print("Updated library:", library)

# 8. Numeric array operations
arr = [5, 10, 15, 20]
print([x + 2 for x in arr])
print([x - 3 for x in arr])
print([x * 3 for x in arr])
print([x / 2 for x in arr])
print("Max:", max(arr))
print("Min:", min(arr))
print("Average:", sum(arr) / len(arr))

# 9. Array manipulation
arr = [1, 2, 3]
arr.append(4)
print("After append:", arr)
arr.pop()
print("After pop:", arr)
arr.insert(1, 99)
print("After insert:", arr)
arr.reverse()
print("After reverse:", arr)
lst = list(arr)
print("Converted to list:", lst)

# 10. Search in array
arr = []
n = int(input("How many elements? "))
for i in range(n):
    arr.append(int(input(f"Element {i+1}: ")))
search = int(input("Enter number to search: "))
if search in arr:
    print("Found at position:", arr.index(search))
else:
    print("Not found")

# 11. Compare two arrays
a1 = [int(input("A1 Element: ")) for _ in range(5)]
a2 = [int(input("A2 Element: ")) for _ in range(5)]
print("Bigger numbers:")
for x, y in zip(a1, a2):
    print(max(x, y))

# 12. Create array with dimensions
rows = int(input("Rows: "))
arr = []
for i in range(rows):
    row = list(map(int, input(f"Row {i+1} values: ").split()))
    arr.append(row)
print("Array:", arr)

# 13. Simple interest
def simple_interest(p, r, t):
    return (p * r * t) / 100
print("Simple Interest:", simple_interest(1000, 5, 2))

# 14. Arithmetic function
def arithmetic(a, b):
    return a + b, a - b, a * b, a / b
print("Arithmetic:", arithmetic(10, 5))

# 15. Function to store multiple strings
def collect_strings():
    lst = []
    while True:
        s = input("Enter string (or 'done'): ")
        if s == 'done':
            break
        lst.append(s)
    return lst
print("Collected strings:", collect_strings())

# 16. Max of three using lambda
max_three = lambda a, b, c: max(a, b, c)
print("Max value:", max_three(3, 9, 6))

# 17. break and pass
for i in range(5):
    if i == 3:
        break
    print("Break example:", i)

for i in range(5):
    if i == 3:
        pass
    print("Pass example:", i)
