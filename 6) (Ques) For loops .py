
# # 1) Print Hello n times

# n = int(input("Number :-"))

# for i in range(n):
#     print("Hello")



# # 2) print n natural numbers

# n = int(input("Number :-"))

# for i in range(1,n+1):
#     print(i)



# # 3) Print n to 1

# n = int(input("Number :-"))

# for i in range(n,0,-1):
#     print(i)



# # 4) Take number as input and print its table

# n = int(input("Number :-"))

# for i in range(1,11):
#     print(f"{n} x {i} = {n*i}")



# # 5) Print sum till n

# n = int(input("Number :-"))

# sum = 0

# for i in range(1,n+1):
#     sum = sum + i

# print(f"Your sum till {n} is {sum}")



# # 6) Print factorial of a number

# n = int(input("Number :- "))

# Factorial = 1

# for i in range(1,n+1):
#     Factorial = Factorial * i

# print(f"Your Factorial is {Factorial}")



# # 7) Print sum of all even and odd number in a range seperately

# n = int(input("Number :- "))

# even_sum = 0
# odd_sum = 0

# for i in range (1,n+1):
#     if i % 2 == 0:
#         even_sum = even_sum + i
#     else:
#         odd_sum = odd_sum + i

# print(f"Odd sum is {odd_sum} and Even sum is {even_sum}")



# # 8) Print all number which are divisible by either 3 or 5 in a range

# n = int(input("Number :- "))

# for i in range (1,n+1):
#     if i%3==0 or i%5==0:
#         print(i)



# # 9) Print all the factors of a nummber

# n = int(input("Number :- "))

# for i in range (1,n+1):
#     if n%i==0:
#         print(i)



# # 10) Print the sum of all factors of a number, 50 - 1 +2 + 5 + 10 + 25 + 50 = 93

# n = int(input("Number :- "))

# sum = 0

# for i in range(1,n+1):
#     if n%i==0:
#         sum = sum + i

# print(f"Your sum is {sum}")



# 10) (Extended version) Print the sum of all factors of a number, 50 - 1 +2 + 5 + 10 + 25 (excluding itself) [Time complexsion used by //]

# n = int(input("Number :- "))

# sum = 0

# for i in range(1,n//2+1):
#     if n%i==0:
#         sum = sum + i

# print(f"Your sum is {sum}")



# 11) Accept a number and check if it is a perfect number or not. A number whose sum of factor is itself(excluding the number itself)

# n = int(input("Number :- "))

# sum = 0

# for i in range(1,n//2+1):
#     if n%i==0 and sum==n:
#         sum = sum + i
#         print("Perfect number")



'------------------------------------------------------'

# n = int(input("Number :- "))

# sum = 0

# for i in range(1,n//2+1):
#     if n%i==0:
#         sum = sum + i

# if sum == n:
#     print("Perfect number")
# else:
#     print("Not a perfect number")

# #approach 2 for (prime number)

# n = int(input("Tell your number :- "))

# for i in range(2,n//2+1):
#     if n%i == 0:
#         print("Your number is composite")
#         break
# else:
#      print("Your number is prime")



# # Break , Continue , Else

# for i in range(1,6):
#     if i==3:
#         break
#     print("How are you")

#     print("What is your name")

#     print("What is your age")


# for i in range(1,6):
#     if i==3:
#         continue
#     print("How are you")

#     print("What is your name")

#     print("What is your age")


# for i in range(1,6):
#     if i==3:
#         break
#     print("How are you")

#     print("What is your name")

#     print("What is your age")




# HCF of 2 Numbers

n1 = int(input("Number 1 :- "))
n2 = int(input("Number 2 :- "))

if n1>n2:
    for i in range(n2+1,0,-1):
        if n1%i==0 and n2%i==0:
            print(f"HCF is {i}")
            break
else:
    for i in range(n1+1,0,-1):
        if n1%i==0 and n2%i==0:
            print(f"HCF is {i}")
            break


















