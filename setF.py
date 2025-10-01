# 1 Create an Area Plot by assuming the relevant data. 

import matplotlib.pyplot as plt

# Sample data
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
sales = [1500, 1800, 2100, 1900, 2500]

plt.fill_between(months, sales, color='skyblue', alpha=0.6)
plt.title('Monthly Sales Area Plot')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.grid(True)
plt.show()

# Create the Regular Expressions to fulfill the following instructions:
# i). to find all the words starting with ‘a’.
# ii). to retrieve the words having 3 or more than 3 and less than 5 characters.
# iii). to retrieve only single digit number from the string.

import re

text = "apple ant axis big bag bat batman abc 1 12 123"

# i) Words starting with 'a'
words_starting_a = re.findall(r'\ba\w*', text)
print("Words starting with 'a':", words_starting_a)

# ii) Words with length between 3 and 4 characters
words_3_to_4 = re.findall(r'\b\w{3,4}\b', text)
print("Words with 3 to 4 characters:", words_3_to_4)

# iii) Only single-digit numbers
single_digits = re.findall(r'\b\d\b', text)
print("Single digit numbers:", single_digits)

# Take two image files, zip it and unzip it to a different location. 

import shutil
import zipfile
import os

def zip_unzip_images():
    # Image paths
    img1 = "image1.jpg"
    img2 = "image2.jpg"
    
    # Zip the images
    with zipfile.ZipFile('images.zip', 'w') as zipf:
        zipf.write(img1)
        zipf.write(img2)

    # Create a new folder to unzip
    os.makedirs('unzipped_images', exist_ok=True)

    # Unzip to the new folder
    with zipfile.ZipFile('images.zip', 'r') as zipf:
        zipf.extractall('unzipped_images')

    print("Images zipped and unzipped successfully.")

zip_unzip_images()

# Take the purchase amount from the user and calculate the following:
# If the amount is <=1000 the shipping charge will be 100, amount>1000 <=2000 
# shipping will be 80, amount >2000<=3000 shipping will be 50, amount >3000 
# shipping will be free and 10% bonus coins. Calculate the total amount to pay and 
# bonus coins credited

def calculate_total():
    amount = float(input("Enter your purchase amount: "))
    
    if amount <= 1000:
        shipping = 100
        bonus = 0
    elif amount <= 2000:
        shipping = 80
        bonus = 0
    elif amount <= 3000:
        shipping = 50
        bonus = 0
    else:
        shipping = 0
        bonus = 0.10 * amount
    
    total = amount + shipping
    print(f"Shipping Charge: Rs. {shipping}")
    print(f"Bonus Coins: Rs. {bonus}")
    print(f"Total Amount to Pay: Rs. {total}")

calculate_total()


# Create and array fill some numeric values into it. Add 2 to all the values, subtract 2 
# from every value, find the maximum value, find sum and find average of all the 
# values.

import numpy as np

arr = np.array([10, 20, 30, 40, 50])

# Add 2 to all elements
added = arr + 2
# Subtract 2 from all elements
subtracted = arr - 2
# Find max, sum, average
maximum = arr.max()
total_sum = arr.sum()
average = arr.mean()

print("Original:", arr)
print("After Adding 2:", added)
print("After Subtracting 2:", subtracted)
print("Maximum Value:", maximum)
print("Sum:", total_sum)
print("Average:", average)

# Take sales of five months in the array, display total sales of five months and average 
# sales.

sales = [15000, 18000, 20000, 22000, 25000]

total_sales = sum(sales)
average_sales = total_sales / len(sales)

print("Total Sales for 5 Months:", total_sales)
print("Average Monthly Sales:", average_sales)

# Create an excel file, add 5 products and its sales in the last month. Create a Bar chart 
# using the above data. Everything must be properly labeled.

# pip install pandas openpyxl

import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Create DataFrame and save to Excel
data = {
    'Product': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Printer'],
    'Sales': [50000, 15000, 12000, 30000, 18000]
}
df = pd.DataFrame(data)
df.to_excel('product_sales.xlsx', index=False)

# Step 2: Read Excel and plot bar chart
df = pd.read_excel('product_sales.xlsx')
plt.bar(df['Product'], df['Sales'], color='teal')
plt.title("Product Sales - Last Month")
plt.xlabel("Product")
plt.ylabel("Sales (in Rs.)")
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()