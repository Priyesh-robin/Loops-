# Control Flow Statements - Loops

# a = 12

# b = 13

# if a>b:
#     print('Hello')
# else:
#     print("How are you")

#two types of loops
#1) For loop
#2) While loop


# -> 1) For Loop


# a = range(1,11)

# for var in a:
#     print('Hi')


# for i in range(1,11):
#     print(var)



#20 -> 70

# for i in range(20,71):
#     print(i)


# #-20 ->  20

# for i in range(-20,21):
#     print(i)


# # 20 -> -50

# for i in range(20,-51,-1):
#     print(i)


# # Print the table of 35

# for i in range(35,351,35):
#     print(i)


# # Print the table of a

# a = int(input("Tell your number :-"))

# for i in range(a,a*10+1,a):
#     print(i)




# -> While Loop


# Sperating all the digits

# n = int(input("Number :- "))

# while n > 0:
#     print(n%10)
#     n = n//10

    


# Sum of all the seprated digits _

# n = int(input("Number :- "))

# sum = 0

# while n > 0:
#     sum = sum + n%10
#     n = n//10
    
# print(sum)




# # print the number in reverse order

# n = int(input("Number :- "))

# copy=n
# num = 0


# while n > 0:
#     num = num*10+n%10
#     n = n//10



# Print the number in reverse order and find out its a palindrome or not

# n = int(input("Number :- "))

# copy=n
# num = 0


# while n > 0:
#     num = num*10+n%10
#     n = n//10

# print(num)
# if num == copy:
#     print('Palindrome')
# else:
#     print("Not a Palindrom")




# -> Find out whether your number is strong or not

# n = int(input("Number :- "))

# copy = n
# sum = 0

# while n > 0:
#     z = n%10
#     fact = 1
#     for i in range (1,z+1):
#         fact = fact * i

#     sum = sum + fact

#     n=n//10

# if copy == sum:
#     print("Your number is strong")
# else:
#     print("Not a strong number")



# # -> find all the digits that are prime in a number

# n = int(input("Number :- "))

# while n>0:
#     z = n%10
#     if z == 2 or z==3 or z== 5 or z==7:
#         print(z)
#     n = n //10



# # -> Find all the prime number in a range (1-n)

# a = int(input("Number :- "))

# for n in range(2,a+1):
#     for i in range (2,n//2+1):
#         if n%i==0: 
#             break
#     else:
#         print(n)



# -> Find all the strong numbers in a range (1-a)

a = int(input("Number :- "))

for n in range(1, a+1):
    copy = n
    sum = 0

    while n > 0:
        z = n % 10
        fact = 1
        for i in range(1, z+1):
            fact = fact * i

        sum = sum + fact
        n = n // 10

    if n == sum:
        print(n)

















