# Q1: Demonstrate \n and \t
long_str = input("Enter a long string for \\n and \\t demo: ")
print("With newline:\n" + long_str)
print("With tab:\t" + long_str)

Q2: Get a string and display 3rd and 5th character
user_str = input("Enter a string: ")
print("3rd character:", user_str[2])
print("5th character:", user_str[4])

# Q3: Add 3 numeric values taken in one variable (assume input like '1 2 3')
nums = input("Enter 3 numbers separated by  space: ")
a, b, c = map(int, nums.split())
print("Sum of the three numbers:", a + b + c)

# Q4: Calculation a*7/b+a with a=2 and b=16
a = 2
b = 16
result = a * 7 / b + a
print("Result of a*7/b+a:", result)

# Q5: Input number, string and list from command line
number = int(input("Enter a number: "))
string = input("Enter a string: ")
list_str = input("Enter a list (comma-separated): ")
user_list = list_str.split(',')

# Q6: Display the inputs from Q5
print(f"The name of file is set2.py and its values are [{number}, '{string}', {user_list}]")

# # Q7: String operations
var_str = input("Enter a string: ")
print("The type of the variable is:", type(var_str))
print("The string is:", var_str)
print("3rd character:", var_str[2] if len(var_str) > 2 else "Too short")
print("4th to 6th characters:", var_str[3:6] if len(var_str) > 5 else "Too short")
# Strings are immutable; simulate change
if len(var_str) > 2:
    var_str = var_str[:2] + 'A' + var_str[3:]
    print("Modified string (3rd char changed to 'A'):", var_str)

# Q8: Octal, Binary and Float conversion
oct_val = int('0o17', 8)
print("Octal to decimal:", oct_val)
bin_val = int('0b1010', 2)
print("Binary to decimal:", bin_val)
float_val = float('10.75')
print("Float to decimal:", int(float_val))

# Q9: List operations
mixed_list = [42, "hello", 3.14, True, [1, 2, 3]]
print("All elements:", mixed_list)
print("Type:", type(mixed_list))
print("First element:", mixed_list[0])
print("4th element using negative index:", mixed_list[-2])
mixed_list[3] = "Changed"
print("List after changing 4th element:", mixed_list)

# Q10: Tuple operations
my_tuple = tuple([1, 2, 3, 4, 5, 6, 7])
# Tuples are immutable; simulate change by creating new tuple
temp_list = list(my_tuple)
temp_list[0] = 99
my_tuple = tuple(temp_list)
print("Modified tuple (1st element):", my_tuple)
print("3rd to 6th elements:", my_tuple[2:6])
print("3rd to 6th elements using negative index:", my_tuple[-5:-1])

# Q11: Dictionary operations
my_dict = {i: f"Value{i}" for i in range(10)}
print("All dictionary elements:", my_dict)
print("Type of dictionary:", type(my_dict))
print("Value at key 7:", my_dict.get(7))
my_dict[7] = "UpdatedValue"
print("Updated dictionary:", my_dict)
print("All values:", list(my_dict.values()))

# Q12: Set operations
my_set = {1, 2, 3, "hello", True}
my_set.add(2)  # duplicate
my_set.add("new1")
my_set.add("new2")
print("Set after adding values:", my_set)
my_set.discard("hello")
my_set.discard(1)
print("Set after removals:", my_set)

# Q13: Immutable Set (frozenset)
frozen = frozenset([1, 2, 3, "immutable"])
print("Frozen set:", frozen)
# Cannot add or remove in frozenset; these lines would raise errors if uncommented
frozen.add("test")  # AttributeError
frozen.remove(1)    # AttributeError

# Q14: Bytes operations
b = bytes([10, 20, 30, 40, 50])
# Negative index not allowed in bytes directly like this: print(b[-1]) => IndexError workaround
print("First element (using positive index):", b[0])
print("Last element:", b[len(b)-1])
# Cannot add values to immutable bytes; simulate:
new_b = b + bytes([60, 70])
print("New bytes:", new_b)
# Can't modify bytes directly (immutable)

# Q15: Bytearray operations
ba = bytearray([10, 20, 30, 40, 50])
print("First element (using positive index):", ba[0])
print("Last element:", ba[-1])
ba.extend([60, 70])
print("Bytearray after adding:", ba)
ba[-1] = 99
print("Bytearray after modifying last:", ba)
ba.pop()
print("Bytearray after removing last:", ba)