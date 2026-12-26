# List 

# # Syntax of list

# l= [12,13,14,15,23,34,34]

# print(l)


# -> Superpowers of List ⚡

# i) Heterogenous nature :-

#  - A list can store any kind of data type at same time
#  Eg. a = [12,23.2,"Hello",[1,33,21],True]



# # ii) Ordered :-

# a = [10,20,30,40,50]

# print(a[0])
# print(a[0:3])



# # iii) Mutable :-

# -  Mutability refers to whether an object's value can be changed after creation. And List allows this

# a = [10,20,3,40,50]

# a[2] = 30

# print(a)

# s = "HeLLO"

# s[1]="E"
# # Strings are immutable



# # iv) Duplicates
# # - List can store duplicate items

# a = [12,12,12,12,12,12]




# -> List Traversing

a = [10,20,30,40,50]

# # Method 1 :- Traversing over elements

# for i in a:
#     print(i)


# # Method 2 :- iterating over index

# for i in range(len(a)):
#     print(f"{i} -> {a[i]}")




# Ques :-

# find whether a list is pallindrome or not

# # Method 1 ->

# a = [20,10,30,40,30,10,20]
# b = []

# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])

# if a == b:
#     print("Pallindromic number")
# else:
#     print("Not a pallindrome")



# Methed 2 ->

a = [10,20,0,30,20,10]
v = len(a)-1
for i in range(0,len(a)//2):
    if a[i] == a[v]:
        v = v - 1
    else:
        print("not a pallindrome")
        break
else:
    print("Pallindrome")




