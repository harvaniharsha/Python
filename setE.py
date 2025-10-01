# 1 Draw the Scatter plot by assuming the appropriate data. 
import matplotlib.pyplot as plt

# Sample data (age vs height of individuals)
ages = [18, 22, 25, 28, 32, 35, 40, 45, 50]
heights = [160, 165, 170, 175, 180, 185, 190, 195, 200]

plt.scatter(ages, heights, color='red')
plt.title('Scatter Plot: Age vs Height')
plt.xlabel('Age (years)')
plt.ylabel('Height (cm)')
plt.show()

# Create a regular expression that fulfills the following requirements:
# i). Retrieve the word starting with 'bs' and 'bm'
# ii). Retrieve the height of students. (i/p: abc 75)

import re

text = "bsample bmango abc 75"

# i) Retrieve words starting with 'bs' or 'bm'
pattern1 = r'\b(b[s|m]\w*)\b'
words_bs_bm = re.findall(pattern1, text)
print("Words starting with 'bs' or 'bm':", words_bs_bm)

# ii) Retrieve the height of students (number after name)
pattern2 = r'\d+'  # Matches digits in the text
heights = re.findall(pattern2, text)
print("Heights of students:", heights)

# Create the Anonymous function that calculates square of the number


square = lambda x: x ** 2
print("Square of 5:", square(5))

# Take the file and write data into it. Count and display number of lines, words and 
# characters.

def file_stats():
    data = "Hello, this is a sample file.\nIt contains multiple lines.\nPython is fun!"
    
    # Writing data to the file
    with open('sample_file.txt', 'w') as file:
        file.write(data)
    
    # Reading file and counting lines, words, and characters
    with open('sample_file.txt', 'r') as file:
        content = file.read()
        lines = content.splitlines()
        words = content.split()
        characters = len(content)
    
    print(f"Number of lines: {len(lines)}")
    print(f"Number of words: {len(words)}")
    print(f"Number of characters: {characters}")

file_stats()

# Take the age of the policy holder and display appropriate discount based on the 
# following conditions: Age<=20 than 20% discount, Age >=21 and <=30 18% 
# discount, Age >=31 and <=40 15% and Age>=41 No discount. If the amount of 
# yearly premium is Rs. 25000/- then how much amount of discount the customer will 
# receive?

def calculate_discount():
    age = int(input("Enter the age of the policy holder: "))
    yearly_premium = 25000
    
    if age <= 20:
        discount = 0.20 * yearly_premium
    elif 21 <= age <= 30:
        discount = 0.18 * yearly_premium
    elif 31 <= age <= 40:
        discount = 0.15 * yearly_premium
    else:
        discount = 0  # No discount for age above 40
    
    print(f"The discount is: Rs. {discount}")
    print(f"The amount after discount is: Rs. {yearly_premium - discount}")

calculate_discount()

# Create an array with appropriate numeric values. Convert the array to 2x3 
# dimensions. Then convert it to the normal 1-dimension array.

import numpy as np

# Creating a 1D array
array_1d = np.array([1, 2, 3, 4, 5, 6])

# Convert to 2x3 matrix
array_2d = array_1d.reshape(2, 3)
print("2x3 Array:\n", array_2d)

# Convert back to 1D array
array_1d_back = array_2d.flatten()
print("1D Array after flattening:", array_1d_back)

# Create an array fill some values and perform the following tasks on it: insert value 
# at the desired position, append the value, deleting the specific value, finding position 
# of the specific element, convert array to list.

import numpy as np

# Creating an array
arr = np.array([10, 20, 30, 40, 50])

# i) Insert value at a specific position (insert 25 at index 2)
arr = np.insert(arr, 2, 25)

# ii) Append value (append 60 at the end)
arr = np.append(arr, 60)

# iii) Delete a specific value (delete 40)
arr = np.delete(arr, np.where(arr == 40))

# iv) Find the position of a specific element (find position of 30)
position = np.where(arr == 30)

# v) Convert array to list
arr_list = arr.tolist()

# Output results
print("Modified Array:", arr)
print("Position of 30:", position[0][0] if len(position[0]) > 0 else "Not found")
print("Array converted to List:", arr_list)

# Create a CSV file having 7 years and raise in the count of the population each year. 
# Using this data, create a Bar chart. Everything must be properly labeled.

Year,Population
2015,1500000
2016,1550000
2017,1600000
2018,1650000
2019,1700000
2020,1750000
2021,1800000
import pandas as pd
import matplotlib.pyplot as plt

# Creating a CSV file with population data
data = {
    'Year': [2015, 2016, 2017, 2018, 2019, 2020, 2021],
    'Population': [1500000, 1550000, 1600000, 1650000, 1700000, 1750000, 1800000]
}

df = pd.DataFrame(data)
df.to_csv('population_data.csv', index=False)

# Reading the CSV file and plotting a Bar Chart
df = pd.read_csv('population_data.csv')

plt.bar(df['Year'], df['Population'], color='skyblue')
plt.xlabel('Year')
plt.ylabel('Population')
plt.title('Population Growth Over 7 Years')
plt.show()