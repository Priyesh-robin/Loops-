

# # Q1) Calculate the average of all the elements in a list :-

# # example:
# # Input : [10 , 20 , 30 , 40]
# # Output : Average = 25.0


# list = [1,2,3,4,5]
# n = len(list)
# sum 

# for elem in list:
#     sum+=elem
# print(f"mean is {sum/n}")




# # Q2) Write a python program to remove duplicate items from the list while keeping 

# # Example : Input : [1,2,3,4,1,4,2,3]
# #           Output : [1,2,3,4]

# # -> Condition don't use set()


# num = [1,3,4,5,3,4,5]
# res = []
# for n in num:
#     if n not in res:
#         res.append(n)
# print(res)




# # Q3) Write a python program to find the largest number in a list

# l = [10,20,30,40,50,32,12,43,21,34,56,78,90,100]

# max = l[0]
# index = 0

# for i in range(1,len(l)):
#     if l[i] > max:
#         index = i
#         max = l[i]


# print(f"Largest number is {max} at index {index}")



# # Q4) Write a python program to find the smallest number in a list

# l = [10,20,30,40,50,32,12,43,21,34,56,78,90,100,3]

# min = l[0]

# for i in range(1,len(l)):
#     if l[i]<min:
#         min = l[i]

# print(f"Smallest number is {min} ")




# # Sorting a list in ascending order 

# a = [12,23,84,10,20]

# for j in range(len(a)-1):
#     for i in range(len(a)-1):
#         if a[i] > a[i+1]:
#             a[i], a[i+1] = a[i+1], a[i]

# print(a)






