# Accept two numeric values from the user. Create a function that displays all the 
# basic arithmetic operations.

# def arithmetic_operations(a, b):
#     print(f"Addition: {a + b}")
#     print(f"Subtraction: {a - b}")
#     print(f"Multiplication: {a * b}")
#     if b != 0:
#         print(f"Division: {a / b}")
#         print(f"Modulus: {a % b}")
#     else:
#         print("Division and modulus not possible (division by zero)")

# Accept user input
# a = float(input("Enter first number: "))
# b = float(input("Enter second number: "))
# arithmetic_operations(a, b)

# Ask user to enter an integer number, display the table of that number using while 
# loop

# num = int(input("Enter an integer number: "))
# i = 1
# print(f"Multiplication table of {num}:")
# while i <= 10:
#     print(f"{num} x {i} = {num * i}")
#     i += 1

# Take a string, write state name and its capital, convert the sting into dictionary. 

input_string = "California:Sacramento,Texas:Austin,Florida:Tallahassee"
state_dict = dict(item.split(":") for item in input_string.split(","))
print("State-Capital Dictionary:", state_dict)

# Take marks of five subjects in an array, display its total, and average.

marks = [int(input(f"Enter marks for subject {i+1}: ")) for i in range(5)]
total = sum(marks)
average = total / len(marks)

print("Total Marks:", total)
print("Average Marks:", average)

# 5 Create the file ask user to enter the data and display it.

filename = "user_data.txt"
data = input("Enter data to write to file: ")

with open(filename, 'w') as file:
    file.write(data)

print("\nData in file:")
with open(filename, 'r') as file:
    print(file.read())


# Create the Regular Expressions to fulfill the following instructions:
# i). to find the words starting with a number
# ii). that retrieve the words having 5-character length
# iii). that replaces a string with the new string

import re

text = "1apple banana 22pear 3mango mango five seven eight"

# i) Words starting with a number
words_starting_with_num = re.findall(r'\b\d\w*', text)
print("Words starting with a number:", words_starting_with_num)

# ii) Words of exactly 5 characters
five_char_words = re.findall(r'\b\w{5}\b', text)
print("5-character words:", five_char_words)

# iii) Replace a word in string
replaced_text = re.sub(r'mango', 'pineapple', text)
print("Text after replacement:", replaced_text)


# Create a Bar chart that demonstrates the voting of five states. Data input is to be 
# taken in the form of dictionary.

import matplotlib.pyplot as plt

voting_data = {
    "California": 3200,
    "Texas": 4500,
    "Florida": 3000,
    "New York": 4100,
    "Illinois": 2800
}

states = list(voting_data.keys())
votes = list(voting_data.values())

plt.bar(states, votes, color='orange')
plt.xlabel("States")
plt.ylabel("Votes")
plt.title("Voting Results by State")
plt.show()

# Create a Line chart by assuming the data.

months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [150, 200, 250, 300, 280]

plt.plot(months, sales, marker='o', linestyle='-', color='green')
plt.xlabel("Month")
plt.ylabel("Sales")
plt.title("Monthly Sales Data")
plt.grid(True)
plt.show()
