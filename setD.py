# 1 Create a function to calculate simple interest. Accept amount from the user

def calculate_simple_interest():
    principal = float(input("Enter the principal amount: "))
    rate = float(input("Enter the rate of interest: "))
    time = float(input("Enter the time (in years): "))
    
    simple_interest = (principal * rate * time) / 100
    print(f"The simple interest is: {simple_interest}")

calculate_simple_interest()

# Create an array in such a way that modifying in one array affects the other array and 
# vice versa

def modify_arrays():
    arr1 = [1, 2, 3, 4, 5]
    arr2 = arr1  # Both arrays refer to the same list object
    
    print("Before modification:")
    print("Array 1:", arr1)
    print("Array 2:", arr2)

    # Modify one array
    arr1[0] = 100

    print("\nAfter modification:")
    print("Array 1:", arr1)
    print("Array 2:", arr2)  # Changes reflected here as well

modify_arrays()

# Rajkot Corporation wants to make simple application to calculate the Water Bill of 
# Rajkotians. Water is being delivered by the Corporation on per litre charges as 
# below: Upto 90 litres – Rs. 0/ltr, Upto 150 litres – Rs. 2/ltr, Upto 250 litres – Rs. 
# 5/ltr, more than 250 litres – Rs. 10/ltr, accept unit consumption from consumers and 
# display the bill amount

def calculate_water_bill():
    consumption = float(input("Enter the water consumption (in litres): "))
    
    if consumption <= 90:
        bill = 0
    elif consumption <= 150:
        bill = (consumption - 90) * 2
    elif consumption <= 250:
        bill = (consumption - 150) * 5 + 120  # Rs. 120 for 90 to 150 litres
    else:
        bill = (consumption - 250) * 10 + 120 + 500  # Rs. 500 for 150 to 250 litres
    
    print(f"The water bill is: Rs. {bill}")

calculate_water_bill()

# Create the Regular Expressions to fulfill the following instructions:
# i). to retrieve only single digits from a string.
# ii). to find the words starting with a number.

import re

text = "I have 2 apples, 5 bananas, and 3 cars. 1orange is there."

# i) Retrieve only single digits
single_digits = re.findall(r'\b\d\b', text)
print("Single digits:", single_digits)

# ii) Find words starting with a number
words_starting_with_number = re.findall(r'\b\d\w*', text)
print("Words starting with a number:", words_starting_with_number)

# Create a file write ‘Atmiya University’ into it. Modify the content of the file and 
# write ‘Atmiya University, Rajkot’. Display the content of the file

def file_operations():
    filename = "university.txt"

    # Write 'Atmiya University' into the file
    with open(filename, "w") as file:
        file.write("Atmiya University")
    
    # Modify the content and write new data
    with open(filename, "w") as file:
        file.write("Atmiya University, Rajkot")
    
    # Read and display the content of the file
    with open(filename, "r") as file:
        content = file.read()
        print("File content:", content)

file_operations()

# Accept the name of the file from the user. Check whether file exists or not. If the 
# file exists display the content on the screen otherwise display the message that the 
# file does not exist

import os

def check_file():
    filename = input("Enter the name of the file: ")
    
    if os.path.exists(filename):
        with open(filename, "r") as file:
            content = file.read()
            print("File content:")
            print(content)
    else:
        print("The file does not exist.")

check_file()

# Create a Bar chart that demonstrates number of admissions in MCA program in last 
# of five years. Data input is to be taken from the of csv file.


Year,Admissions
2019,120
2020,150
2021,170
2022,200
2023,220
import pandas as pd
import matplotlib.pyplot as plt

def plot_admissions_chart():
    # Read data from CSV file
    filename = "mca_admissions.csv"
    data = pd.read_csv(filename)
    
    # Extract year and admissions data
    years = data['Year']
    admissions = data['Admissions']
    
    # Create a bar chart
    plt.bar(years, admissions, color='skyblue')
    plt.xlabel("Year")
    plt.ylabel("Number of Admissions")
    plt.title("MCA Program Admissions in Last 5 Years")
    plt.show()

plot_admissions_chart()