
# 1) take 3 int inputs from user and check and print the result
# all are equal , any of two are equal , no numbers are equal

# A = int(input("A :-"))
# B = int(input("B :-"))
# C = int(input("C :-"))

# if A==B and B==C and A==C:
#     print("All numbers are equal")
# elif A==B or C==B or A==C:
#     print("Any two numbers are equal") 
# else:
#     print("None of them are equal")


# 2) accept the gender from the user as char and print the statement gm sir/mam (based on gender)

# Gender = input("Gender (M or F) :-")

# if Gender == "M" or Gender == "m":
#     print("Good Morning, Sir")
# elif Gender == "F" or Gender == "f":
#     print("Good Morning, Mam")
# else:
#     print("Wrong input")


# 3) check whether given number is even or odd

# Num = int(input("Num :- "))

# if Num % 2 == 0:
#     print("Given number is even.")
# else:
#     print("Given number is odd.")


# 4) Valid voter on the basis of age

# Name = input("Name :-")
# Age = int(input("Age :-"))

# if Age>= 18:
#     print(f"Hello {Name}, you are elegible to vote.")
# else:
#     print(f"Sorry {Name}, you cannot vote.")


# 5) Accept a year and find out its a leap year or not

# Year = int(input("Year :-"))

# if Year%100 != 0 and Year%4 == 0 or Year%400 == 0:
#     print("Leap Year") 
# else:
#     print("Not a Leap year")


# (Again)

# Year = int(input("Year :- "))

# # if Year % 4 == 0:
# #     print("Leap Year")

# # elif Year % 100 == 0:
# #     print("Not a Leap Year")

# # elif Year % 400 == 0:
# #     print('Leap Year')


# # 2) 
# if (Year % 4 == 0 and Year % 100 != 0) or (Year % 400 ==0):
#     print('Leap Year')
# else:
#     print('Not a Leap Year')



# 6) Time based greeting

# Time = int(input('Time :-'))

# if Time<0 or Time>23:
#     print('Invalid Time')
# elif Time>=5 and Time<=11:
#     print('Good Morning')
# elif Time>=12 and Time<=16:
#     print('Good Afternoon')
# elif Time>=17 and Time<=20:
#     print('Good Evening')
# else:
#     print('Good Night')



# 7) 

a = int(input('a :-'))
b = int(input('b :-'))
c = int(input('c :-'))

if a==b and a==c and b==c:
    print('All numbers are equal')
elif a>=b and a>=c:
    print(f'{a} is greatest')
elif b>=a and b>=c:
    print(f'{b} is greatest')
else:
    print(f'{c} is greatest')





