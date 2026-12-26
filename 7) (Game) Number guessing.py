

# # 1) -> Number guessing game


# import random

# secret = random.randint(1,100)

# attemts = 0
# guess = None

# print("Guess Number Between 1 and 100")

# while guess != secret:
#     guess = int(input("Guess a Number :- "))
#     attemts += 1

#     if guess < secret:
#         print("Too low")
#     elif guess > secret:
#         print("Too High")


# print("Correct ! You guessed")



# 2) -> Head or Tail


import random

score = 0
guess = input("Enter Head or Tail'(h/t)'")

while guess == random.choice(['h','t']):
    score += 1
    print('correct', score)
    guess = input('Head or Tail? (h/t)')
print('Wrong! Game Over' , "Final Score" , score)





