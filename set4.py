
# 1. Smaller and Bigger
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Smaller number:", min(a, b))
print("Bigger number:", max(a, b))

# 2. Divisible by 5
n = int(input("Enter a number: "))
if n % 5 == 0:
    print("Divisible by 5")
else:
    print("Not divisible by 5")

# # 3. Between 0 and 100
n = int(input("Enter a number: "))
if 0 <= n <= 100:
    print("Number is between 0 and 100")
else:
    print("Number is not in range")

# # 4. Length and 4-digit check
num = input("Enter a number: ")
print("Length of number:", len(num))
if len(num) == 4:
    print("It is a four-digit number")
else:
    print("It is not a four-digit number")

# # 5. Day of the week
day = int(input("Enter a number (1-7): "))
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
if 1 <= day <= 7:
    print("Day of the week:", days[day - 1])
else:
    print("Invalid day number")

# # 6. Arithmetic operations
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("1. Add\n2. Subtract\n3. Multiply\n4. Divide")
choice = int(input("Enter your choice: "))
if choice == 1:
    print("Sum:", a + b)
elif choice == 2:
    print("Difference:", a - b)
elif choice == 3:
    print("Product:", a * b)
elif choice == 4:
    if b != 0:
        print("Quotient:", a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid choice")

# # 7. Count vowels and consonants
s = input("Enter a string: ").lower()
vowels = 'aeiou'
v_count = 0
c_count = 0
for ch in s:
    if ch in vowels:
        v_count += 1
    elif ch.isalpha():
        c_count += 1
print("Vowels:", v_count)
print("Consonants:", c_count)

# # 8. Table of a number
n = int(input("Enter a number for table: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n*i}")

# # 9. Square and cube 1-10
for i in range(1, 11):
    print(f"{i} squared is {i**2}, cubed is {i**3}")

# # 10. Convert string to uppercase
s = input("Enter a string: ")
print("Uppercase:", s.upper())

# # 11. Patterns using loop
print("i) 1 to 10:")
for i in range(1, 11):
    print(i, end=' ')
print("\n\nii) 10 to 1:")
for i in range(10, 0, -1):
    print(i, end=' ')
print("\n\niii) 1 3 5 7 9:")
for i in range(1, 11, 2):
    print(i, end=' ')
print("\n\niv) 2 4 6 8 10:")
for i in range(2, 11, 2):
    print(i, end=' ')
print()

# 12. Power of 2 sequence
n = 1
while n <= 1024:
    print(n, end=' ')
    n *= 2
print()

# # 13. Table again
n = int(input("Enter a number to print its table: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n*i}")

# # 14. Sum of numbers
numbers = input("Enter numbers separated by space: ").split()
total = 0
for num in numbers:
    total += int(num)
print("Sum of numbers:", total)

# # 15. Count of numbers
numbers = input("Enter numbers separated by space: ").split()
print("Count of numbers entered:", len(numbers))

# # 16. Count of zeros
n = input("Enter a number: ")
print("Number of zeros:", n.count('0'))

# # 17. Even or odd with repeat
while True:
    n = int(input("Enter the number: "))
    if n % 2 == 0:
        print(f"{n} is an even number")
    else:
        print(f"{n} is an odd number")
    again = input("Do you want to check another number? (Y/N): ")
    if again.lower() != 'y':
        break
