# n = 256
# revNum = 0
# while n > 0:
#     extDig = n % 10
#     revNum = revNum*10 + extDig
#     n //= 10

# print("Reverse of the number is ", revNum)

#guessing the random number

import random

rand = random.randint(1, 10)
turns = 0

while True:
    inp = int(input("Enter your number: "))
    turns += 1
    if inp == rand:
        print("Correct Guess!!")
        break
    elif inp > rand:
        print("guess lower")
    elif inp < rand:
        print("guess higher")
    else:
        print("Wrong Guess")

print(f"Total turns took: {turns}")
