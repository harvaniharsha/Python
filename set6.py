# 1:
# data = input("Enter some data to store in 'sample.txt': ")
# with open("sample.txt", "w") as file:
#     file.write(data)
# print("Data written to sample.txt.")

# 2:
# with open("sample.txt", "r") as file:
#     content = file.read()
#     print("File contents:")
#     print(content)

# 3:
# append_data = input("Enter data to append to 'sample.txt': ")
# with open("sample.txt", "a") as file:
#     file.write("\n" + append_data)

# 4:
# with open("sample.txt", "r") as file:
#     print("Updated file contents:")
#     print(file.read())

# 5:
# import os
# filename = input("Enter the file name: ")
# if os.path.exists(filename):
#     with open(filename, "r") as file:
#         print("File contents:")
#         print(file.read())
# else:
#     print("File not found.")
# filename = input("Enter the file name: ")
# if os.path.exists(filename):
#     with open(filename, "r") as file:
#         content = file.read()
#         char_count = len(content)
#         word_count = len(content.split())
#         line_count = len(content.splitlines())
#         print("Number of characters:", char_count)
#         print("Number of words:", word_count)
#         print("Number of lines:", line_count)
# else:
#     print("File not found.")

# 6:
# import pickle
# # Store subjects in a binary file
# subjects = ["Python", "Maths", "Physics", "English", "Stats"]
# with open("subjects.dat", "wb") as f:
#     pickle.dump(subjects, f)

# # Read subject by number
# with open("subjects.dat", "rb") as f:
#     loaded_subjects = pickle.load(f)
#     index = int(input("Enter subject number (1 to 5): ")) - 1
    # if 0 <= index < len(loaded_subjects):
    #     print("Subject:", loaded_subjects[index])
    # else:
    #     print("Invalid subject number.")

# 7:
# import shutil
# import zipfile

# # Copy image from img1 to img2
# shutil.copy("img1.jpg", "img2.jpg")  # Ensure img1.jpg exists

# # Create a zip file with both images
# with zipfile.ZipFile("imp_img.zip", "w") as zipf:
#     zipf.write("img1.jpg")
#     zipf.write("img2.jpg")
# print("Images zipped successfully.")

# 8:
# import pickle

# def save_marks():
#     data = {}
#     for _ in range(3):
#         subject = input("Enter subject: ")
#         marks = int(input("Enter marks: "))
#         data[subject] = marks
#     with open("marks.dat", "wb") as f:
#         pickle.dump(data, f)

# def view_marks():
#     with open("marks.dat", "rb") as f:
#         data = pickle.load(f)
#         for k, v in data.items():
#             print(f"{k}: {v}")

# def edit_marks():
#     with open("marks.dat", "rb") as f:
#         data = pickle.load(f)
#     subject = input("Enter subject to edit: ")
#     if subject in data:
#         data[subject] = int(input("Enter new marks: "))
#         with open("marks.dat", "wb") as f:
#             pickle.dump(data, f)
#         print("Marks updated.")
#     else:
#         print("Subject not found.")

# # Menu
# while True:
#     print("\n1. Save Data\n2. View Data\n3. Edit Marks\n4. Exit")
#     choice = input("Enter choice: ")
#     if choice == "1":
#         save_marks()
#     elif choice == "2":
#         view_marks()
#     elif choice == "3":
#         edit_marks()
#     elif choice == "4":
#         break

# 9:
# import re

# s = "sana soap sun site @hello 123start 45test date:12/03/2024 Aadhar: Raj 1234-5678-9123"

# # a) Words starting with 's' and 4 characters long
# print("Words starting with 's' and 4 letters:", re.findall(r"\bs\w{3}\b", s))

# # b) Split string on special characters
# print("Split on special characters:", re.split(r"[@:]", s))

# # c) Words starting with number
# print("Words starting with number:", re.findall(r"\b\d\w*", s))

# # d) Words with 3 to 5 characters
# print("Words with 3 to 5 characters:", re.findall(r"\b\w{3,5}\b", s))

# # e) Dates
# print("Dates found:", re.findall(r"\d{2}/\d{2}/\d{4}", s))

# # f) Extract Aadhar number
# print("Aadhar number:", re.findall(r"\d{4}-\d{4}-\d{4}", s))

# # g) Words starting with 'at' or 'ap'
# print("Words starting with 'at' or 'ap':", re.findall(r"\b(at|ap)\w*", s))

# # h) Check if string starts with 'at'
# check_str = "atmosphere"
# if re.match(r"^at", check_str):
#     print("String starts with 'at'")
# else:
#     print("String does not start with 'at'")

# 10:
# # a) pandas
# # b) openpyxl
# # c) pd.read_csv()
# # d) pd.read_excel()
# # e) tuple() or ast.literal_eval() (if reading from a string in a file)

# 11:
# employees = [
#     {"empid": 1, "name": "Raj", "city": "Mumbai", "salary": 28000},
#     {"empid": 2, "name": "Simran", "city": "Delhi", "salary": 24000},
#     {"empid": 3, "name": "Aman", "city": "Mumbai", "salary": 26000},
#     {"empid": 4, "name": "John", "city": "Pune", "salary": 30000},
#     {"empid": 5, "name": "Meena", "city": "Chennai", "salary": 23000},
#     {"empid": 6, "name": "Ali", "city": "Mumbai", "salary": 25000},
#     {"empid": 7, "name": "Riya", "city": "Delhi", "salary": 27000},
#     {"empid": 8, "name": "Karan", "city": "Bangalore", "salary": 31000},
#     {"empid": 9, "name": "Seema", "city": "Mumbai", "salary": 26000},
#     {"empid": 10, "name": "Asha", "city": "Pune", "salary": 22000}
# ]

# # a. First 3 records
# print("First 3 records:", employees[:3])

# # b. Last 5 records
# print("Last 5 records:", employees[-5:])

# # c. Name and City only
# print("Name and City:")
# for e in employees:
#     print(e["name"], e["city"])

# # d. Employees from Mumbai
# print("Employees from Mumbai:")
# for e in employees:
#     if e["city"].lower() == "mumbai":
#         print(e)

# # e. Names of employees from Mumbai
# print("Names of Mumbai employees:")
# for e in employees:
#     if e["city"].lower() == "mumbai":
#         print(e["name"])

# f. Employees with salary > 25000
# print("Employees with salary > 25000:")
# for e in employees:
#     if e["salary"] > 25000:
#         print(e)

# 12:
# import pandas as pd
# import matplotlib.pyplot as plt

# data = {
#     "Subjects": ["Math", "Science", "English", "Hindi", "Social"],
#     "Marks": [85, 90, 78, 88, 76]
# }

# df = pd.DataFrame(data)
# df.to_excel("marks.xlsx", index=False)
# print("Excel file 'marks.xlsx' created.")

# # Plot bar graph
# plt.bar(df["Subjects"], df["Marks"], color='skyblue')
# plt.xlabel("Subjects")
# plt.ylabel("Marks")
# plt.title("Marks in 5 Subjects")
# plt.tight_layout()
# plt.show()

# 13:
# sources = ['Income Tax', 'GST', 'Customs', 'Excise', 'Others']
# values = [30, 40, 10, 10, 10]

# plt.pie(values, labels=sources, autopct='%1.1f%%', startangle=140)
# plt.title("Government Income Sources")
# plt.axis('equal')     
# plt.show()

# 14:
# years = list(range(2015, 2025))
# bse_index = [27000, 29000, 31000, 34000, 38000, 41000, 48000, 52000, 56000, 61000]

# plt.plot(years, bse_index, marker='o', color='green')
# plt.xlabel("Year")
# plt.ylabel("BSE Index")
# plt.title("BSE Index (2015–2024)")
# plt.grid(True)
# plt.tight_layout()
# plt.show()

# 15:
# import numpy as np
# students = ['Alice', 'Bob', 'Charlie']
# math_marks = [85, 90, 75]
# science_marks = [88, 92, 80]
# x = np.arange(len(students))
# width = 0.35
# plt.bar(x - width/2, math_marks, width, label='Math')
# plt.bar(x + width/2, science_marks, width, label='Science')
# plt.xlabel("Students")
# plt.ylabel("Marks")
# plt.title("Comparison of Marks")
# plt.xticks(x, students)
# plt.legend()
# plt.tight_layout()
# plt.show()
