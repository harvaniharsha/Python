print("Name: John Doe")
print("College: XYZ College of Engineering")

print("Name: John Doe")
print("Address: 123, Main Street")
print("City: New York")
print("Zip: 10001")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b if b != 0 else "Cannot divide by zero")
print("Modulus:", a % b if b != 0 else "Undefined")

p = float(input("Enter principal amount: "))
r = float(input("Enter rate of interest: "))
t = float(input("Enter time in years: "))
si = (p * r * t) / 100
print("Simple Interest:", si)

salary = float(input("Enter your salary: "))
bonus = salary * 0.10
print("Bonus (10%):", bonus)

km = float(input("Enter distance in kilometers: "))
meters = km * 1000
print("Distance in meters:", meters)

km = float(input("Enter distance between two cities in kilometers: "))
meters = km * 1000
feet = km * 3280.84
inches = km * 39370.1
centimeters = km * 100000

print("Distance in meters:", meters)
print("Distance in feet:", feet)
print("Distance in inches:", inches)
print("Distance in centimeters:", centimeters)
																			