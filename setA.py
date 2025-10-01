# 1]Write a function that takes any number of integer values, print the sum of all the 
# numbers. 
# def sum_numbers(*args):
#     total = sum(args)
#     print("Sum of numbers:", total)
# sum_numbers(5, 10, 15, 20)


# 2 Ask user to enter an integer number, display the table of that number using for loop.

# num = int(input("Enter an integer number: "))
# print(f"Multiplication table for {num}:")
# for i in range(1, 11):
#     print(f"{num} x {i} = {num * i}")


# 3]Take a list, store names of five states, take another list store capital of those states. 
# Convert the lists into dictionary.

# states = ["California", "Texas", "Florida", "New York", "Illinois"]
# capitals = ["Sacramento", "Austin", "Tallahassee", "Albany", "Springfield"]

# state_capital_dict = dict(zip(states, capitals))
# print("State-Capital Dictionary:", state_capital_dict)


# Take voting of five cities in an array, display its total, and average. 

# voting = [1200, 3400, 2750, 4000, 1500]
# total_votes = sum(voting)
# average_votes = total_votes / len(voting)

# print("Total votes:", total_votes)
# print("Average votes:", average_votes)

# Create an image file copy and create the other file. 

# def copy_image(source_path, destination_path):
#     with open(source_path, 'rb') as src_file:
#         data = src_file.read()
#     with open(destination_path, 'wb') as dest_file:
#         dest_file.write(data)

# Create the Regular Expressions to fulfill following instructions:
# i). that splits the string where one or more non-alphanumeric is found.
# ii). that retrieve the words having 5 or more-character length.
# iii). to retrieve only single digits from a string

# import re

# sample_text = "Hello! This is a sample#string, with: numbers like 1, 23 and symbols!"
# split_result = re.split(r'\W+', sample_text)
# print("Split result:", split_result)
# long_words = re.findall(r'\b\w{5,}\b', sample_text)
# print("Words with 5 or more characters:", long_words)
# digits = re.findall(r'\b\d\b', sample_text)
# print("Single digits:", digits)

# Create a Bar chart that demonstrates the voting of five states. Data input is to be 
# taken in the form of tuple.

# import matplotlib.pyplot as plt

# voting_data = (("California", 3200), ("Texas", 4500), ("Florida", 3000), ("New York", 4100), ("Illinois", 2800))

# states = [item[0] for item in voting_data]
# votes = [item[1] for item in voting_data]

# plt.bar(states, votes, color='skyblue')
# plt.xlabel("States")
# plt.ylabel("Votes")
# plt.title("Voting Results by State")
# plt.show()


# Create a Pie chart that demonstrates the voting of five states

# plt.pie(votes, labels=states, startangle=140)
# plt.title("Voting Share by State")
# plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
# plt.show()