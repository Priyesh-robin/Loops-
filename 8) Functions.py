



# def brother(name):
#     print(f"Hello your name is {name}")

# brother("Harsh")
# brother('Vedant ')
# brother('Aditya')




# -> Parameters and arguments

# def addition(a,b,c):
#     print(f"Your sum of 3 numbers is {a+b+c}")

# addition(12,12,12)




# -> Types of agruments/parameters

# 1) Positional Agruments

# def info(Name,age,number,email):
#     print(f"Your name is {Name}")
#     print(f"Your age is {age}")
#     print(f"Your number is {number}")
#     print(f"Your email is {email}")


# Situation 1 -> You have to provide age before name

# You have default arguments

# info(age=23,name="Robin",number=983748829,email="ahaha.com")

# info("Robin",23,email= "jhaks",number=9173917487)


# - You cannot use any positional arguments after keyword argument



# Situation 2 -> You dont have the number of 1 student

# - Here you can use default parameters

# def info(Name,age,email,number=None):
#     print(f"Your name is {Name}")
#     print(f"Your age is {age}")
#     print(f"Your number is {number}")
#     print(f"Your email is {email}")

# info("Harsh",23,"Harsh@gmail.com")


# After default parameter you cannot use normal parameters




# # -> Stack Memory

# def Hello1():
#     Hello2
#     print("Hello1")

# def Hello2():
#     Hello3
#     print("Hello2")

# def Hello3():
#     Hello4
#     print("Hello3")

# def Hello4():
#     print("Hello4")

# Hello1()



# # -> Return Keyword

# def Hello():
#     print("How are you")
#     return "What is your name"

# print(Hello())




# # Q) Print numbers from 1 to 500

# # You cannot use for loop , while loop , print 1000 times

# def num(n):
#     if n==501:
#         return None
#     print(n)
#     num(n+1)

# num(1)




# # Q) Print numbers from 500 to 1

# def num(n):
#     if n==501:
#         return None
#     num(n+1)
#     print(n)

# num(1)






