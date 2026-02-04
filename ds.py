#list
# even = []
# odd = []

# numbers = [1, 2, 3, 4, 5, 6, 7, 5, 4, 3]

# for num in numbers:
#     if num % 2 == 0:
#         even.append(num)
#     else:
#         odd.append(num)

# print("Even:", even)
# print("Odd:", odd)

# #tuple
# a=(1,)
# print(type(a))

#set
# a={"hii","hello","world","bye"}
# b={"world","bye","morning","evening"}
# print(a.union(b))
# print(a.intersection(b))
# print(a.symmetric_difference(b))

#dictionary

# a={'a':45.67,'hii':"hello"}
# a.clear()
# a.pop('a')
# a.popitem()
# del a
# print(type(a))



# Task-1
# even=[]
# odd=[]
# test_list=[23,45,34,5,3,2,5,8,3,6]

# for i in test_list:
#     if i % 2 == 0:
#         even.append(i)
#     else:
#         odd.append(i)
# print(even,odd)


# Taks-2
a={}
for i in range(1,11):
    user_input=input("enter the value")
    a[i]=user_input
print(a)
