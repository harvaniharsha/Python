# for i in range(5):
#     for j in range(1+i):
#         print("*",end=" ")
#     print(" ")

# for i in range(5):
#     for j in range(5-i):
#         print("*",end=" ")
#     print(" ")

# for i in range(5):
#     for j in range(4 - i):
#         print(" ",end=" ")
#     for k in range(1 + i):
#         print("*",end=" ")
#     print(" ")



# for i in range(5):
#     for j in range(1 + i):
#         print(" ",end=" ")
#     for k in range(5 - i):
#         print("*",end=" ")
#     print(" ")

# for i in range(5):
#     for j in range(4 - i):
#         print(" ",end=" ")
#     for k in range(2 * i + 1):
#         print("*",end=" ")
#     print(" ")

# for i in range(5):
#     for j in range(5):
#         print("*",end=" ")
#     print(" ")

# for i in range(5):
#     for j in range(5):
#         if i == 0 or i == 2 or j == 0:
#             print("*",end=" ")
#     print(" ")


for i in range(5):
    for j in range(5):
        if i == 0 or i == 2 or i == 4 or i == 1 and j == 0 or i == 3 and j == 4:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print(" ")