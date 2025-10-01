

# 1. Salary Calculation
basic_salary = float(input("Enter your basic salary: "))
ta = basic_salary * 0.04
da = basic_salary a* 0.30
hra = basic_salary * 0.15
tax = basic_salary * 0.03
pf = basic_salary * 0.12
net_salary = basic_salary + ta + da + hra - tax - pf
print(f"Net Salary: {net_salary:.2f}")

2. Total marks and percentage
marks = list(map(int, input("Enter marks of 5 subjects separated by space: ").split()))
total = sum(marks)
percentage = total / 5
print(f"Total Marks: {total}")
print(f"Percentage: {percentage:.2f}%")

3. Water Bill Calculator
units = int(input("Enter water usage in litres: "))
if units <= 90:
    bill = 0
elif units <= 150:
    bill = (units - 90) * 2
elif units <= 250:
    bill = (60 * 2) + (units - 150) * 5
else:
    bill = (60 * 2) + (100 * 5) + (units - 250) * 10
print(f"Water bill amount: Rs. {bill}")

# 4. Grade Allocator
marks = int(input("Enter student's marks: "))
if marks > 90:
    grade = "A1"
elif marks > 80:
    grade = "A"
elif marks > 70:
    grade = "B1"
elif marks > 60:
    grade = "B"
elif marks > 50:
    grade = "Can do Better!"
else:
    grade = "Need to work hard."
print(f"Student Grade: {grade}")

# 5. Income Tax Calculator
income = float(input("Enter yearly income: "))
if income <= 800000:
    tax = 0
elif income <= 1000000:
    tax = income * 0.15
elif income <= 2000000:
    tax = income * 0.20
else:
    tax = income * 0.30
print(f"Tax to be paid: Rs. {tax:.2f}")

# # 6. Smallest and Largest of Two Numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Smallest:", min(a, b))
print("Largest:", max(a, b))

# 7. Highest Marks Among 4 Students
marks = list(map(int, input("Enter marks of 4 students separated by space: ").split()))
print("Highest mark is:", max(marks))

# 8. Online Shipping Calculator
amount = float(input("Enter shopping amount: "))
if amount < 1500:
    shipping = 100
    needed = 1500 - amount
    print(f"Please purchase Rs. {needed:.2f} more to avail shipping charge of Rs. 80/-")
    print(f"Please pay: Rs. {amount + shipping:.2f}")
elif amount < 3000:
    shipping = 70
    needed = 3000 - amount
    print(f"Please purchase Rs. {needed:.2f} more to avail shipping charge of Rs. 50/-")
    print(f"Please pay: Rs. {amount + shipping:.2f}")
else:
    discount = amount * 0.07
    final_amount = amount - discount
    print(f"You saved: Rs. {discount:.2f}")
    print(f"Please pay: Rs. {final_amount:.2f}")
