# Accept the string from the user; display the message whether the entered string is 
# # palindrome or not.

# def check_palindrome():
#     user_input = input("Enter a string: ").lower().replace(" ", "")  # Make it case-insensitive and remove spaces
#     if user_input == user_input[::-1]:
#         print("The entered string is a palindrome.")
#     else:
#         print("The entered string is NOT a palindrome.")

# check_palindrome()

# #  Take two arrays and enter 5 digits in both arrays. Compare the corresponding 
# # element from each array and display only the bigger number.

# def compare_arrays():
#     arr1 = [int(input(f"Enter digit {i+1} for the first array: ")) for i in range(5)]
#     arr2 = [int(input(f"Enter digit {i+1} for the second array: ")) for i in range(5)]
    
#     for i in range(5):
#         print(f"Comparing {arr1[i]} and {arr2[i]}: ", max(arr1[i], arr2[i]))

# compare_arrays()

# # Create the Regular Expressions to fulfill the following instructions:
# # i). that retrieve the words having 5 or more-character length.
# # ii). that replaces a string with the new string

# import re

# text = "This is a simple example of a text with different lengths like elephant, dog, and cat"

# # i) Retrieve words with 5 or more characters
# long_words = re.findall(r'\b\w{5,}\b', text)
# print("Words with 5 or more characters:", long_words)

# # ii) Replace the word "dog" with "puppy"
# replaced_text = re.sub(r'\bdog\b', 'puppy', text)
# print("Text after replacement:", replaced_text)


# # A tuition class owner wants to make a simple application to allocate grades to the 
# # students based on marks student have scored. Accept marks from the students. 
# # Marks more than 90 – A1 grade, Marks 80 or less than or equal 90 – A grade, Marks 
# # 70 or less than or equal 80 – B1, Marks 60 or less than or equal 70 – B Marks, 50 or 
# # less than or equal 60 – Can do Better! Marks < 50 – Need to work hard.

# def grade_allocation():
#     marks = int(input("Enter the marks of the student: "))

#     if marks > 90:
#         print("Grade: A1")
#     elif marks <= 90 and marks >= 80:
#         print("Grade: A")
#     elif marks < 80 and marks >= 70:
#         print("Grade: B1")
#     elif marks < 70 and marks >= 60:
#         print("Grade: B")
#     elif marks < 60 and marks >= 50:
#         print("Grade: Can do Better!")
#     else:
#         print("Grade: Need to work hard.")

# grade_allocation()

# # Create a function that has two parameters enrolment and name. When calling the 
# # function if the name is not passed, then by default ‘ABC’ must be taken. Store this 
# # value in the file and display it

# def store_student_info(enrolment, name="ABC"):
#     with open("student_info.txt", "w") as file:
#         file.write(f"Enrollment: {enrolment}\nName: {name}")
#     print(f"Information stored: Enrollment = {enrolment}, Name = {name}")

# enrolment = input("Enter the enrollment number: ")
# name = input("Enter the name (Leave empty for default 'ABC'): ")
# store_student_info(enrolment, name if name else "ABC")

# # Create an image file copy and create the other file. Zip both files and unzip it.

# # Copy an image file.

# # Zip the image files into a .zip file.

# # Unzip it.
# import shutil
# import zipfile

# def copy_and_zip_image():
#     # Step 1: Copy Image File
#     shutil.copy('source_image.jpg', 'copy_image.jpg')

#     # Step 2: Zip both files
#     with zipfile.ZipFile('images.zip', 'w') as zipf:
#         zipf.write('copy_image.jpg')
#         zipf.write('source_image.jpg')

#     # Step 3: Unzip the files
#     with zipfile.ZipFile('images.zip', 'r') as zipf:
#         zipf.extractall('extracted_images')
#     print("Files copied, zipped, and unzipped successfully.")

# copy_and_zip_image()

# Create a pie chart that demonstrates admissions of five programs. Data input is to 
# be taken from the excel file. Program name: MCA, BCA, BSCIT, BCAIIP, MSCIT.

import pandas as pd
import matplotlib.pyplot as plt

# Load Excel data
# Sample format of Excel: Program Name | Number of Admissions
data = pd.read_excel('admissions_data.xlsx')  # Make sure your Excel file is in the correct format and path

# Assuming the structure is [Program Name, Number of Admissions]
programs = data['Program Name']
admissions = data['Number of Admissions']

# Create a pie chart
plt.pie(admissions, labels=programs, autopct='%1.1f%%', startangle=140)
plt.title('Admissions Distribution')
plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
plt.show()