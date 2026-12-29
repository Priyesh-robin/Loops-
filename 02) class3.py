#indexing and slicing in string
# a = "sheryinas"

# print(a[-6:-10:-1])

#type conversion and casting 


#1) int()
#2) float()
#3) str()
#4) bool()

# age = '32'
# print(type(age))
# age = int(age)
# print(type(age))

a=45.12
b=0
c=0.0
d='Hello' 
e=''
f=None

#input and output

age=24
name='harsh'

#1st way of using variables in statement

# print('Hello',name,'your age is',age)


# #2nd way we can use a formatted string

# print(f'Hello {name} your age is {age}')


#inputs

# age = int(input("What is your age ? :- "))

# print(f"How are you your age is {age}")


# a = 12
# b = 30

# #arithematic operators
# #(+,-,*,/,//,%,**)
# print(a+b)
# print(a-b)
# print(a*3)

# print(13.6*5) #66.0 -> final ans will be inn float
# print(int(30/6))
# #basic division will alwayys give you answer in float


# print(20//5)
# #this will automatically change your data type into integer


# # % -> this operator will give you remainder 
# print(26%5)


# # ** -> this poperator is used for power calculations
# print(12**2)



#take input of 3 numbers - principle , rate , time 
#calculate there simple intrest 
#also calculate the compound intrest

# p = int(input("principle :-"))
# r = float(input("rate :-"))
# t = int(input("time :-"))

# si = (p*r*t)/100
# ci = (p*(1+(r/100))**t)-p


# print(f"your simple intrest is {si}")
# print(f"your compound intrest is {ci} ")



#assignment operators 
#shorthand operators 
#(+= , -= ,*= , /= , //= , %= , **)

# a = 10 
# a += 10 

# print(a)



#comparision operators 
#comparision operator results will always be in boolean
#(== , != , < , > , <= , >=)


# print (12==12)
# print (45 != 34)
# print (5 >5)
# print (5<=6)


a = 10 
b = 20 
c = 30 
d = 4

# logical operators 
#(and . or . not)
# 1) and operator -> all operations must be true then only the result wil be true if even a single comparision is false whole result 
#    will be false 

# print (c>b and c>a and c>d)

# # 2) or operator -> out of all the comparision if even a single comparision is true then the 
# #    whole result will be true 

# print(12 != 12 or 32 > 32 or 45 > 32)


# 3) not operator -> this operator converts true to false and false to true 

print((not 12!=12 or 12==34 or not bool(0)) or (23 ==23 and 45 !=43 and 34 > 89))


















































