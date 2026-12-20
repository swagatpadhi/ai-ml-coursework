 # For loop

# for i in range(1, 21, 1):
#     print(i)

# for i in range(10, -1, -1):
#     print(i)

# for i in range(-5, -16, -1):
#     print(i)

# n = int(input("Please enter your number: "))

# for i in range(1, 11, 1):
#     print(f"{n} X {i} = {n*i}")

# for x in range(1, 6):
#     print(x)

#Loops on Strings

# str = "Hi Merry Christmas"

# for i in range(len(str)):
#     print(str[i])

#Accessing each character of String, not indices

# str = "Happy New Year 2027"

# for i in str:
#     print(i)
#     print(type(i))

#Q1

# n = int(input("Please enter a number: "))

# for i in range(1, n+1):
#     print(f"{i}. Hello World")

#Q2

# n = int(input("Please enter a number: "))

# for i in range(1, n+1):
#     print(i)

# for i in range(n, 0, -1):
#     print(i)

# sum = 0

# for i in range(1, n+1, 1):
#     sum += i

# print(sum)

# fact = 1

# if n == 0 or n == 1:
#     print(f"Factorial of {n} = 1")
# else:
#     for i in range(1, n+1):
#         fact *= i
#     print(fact)

# evenSum = 0
# oddSum = 0
# for i in range(1, n+1, 1):
#     if i % 2 == 0:
#         evenSum += i
#     else:
#         oddSum += i

# print(f"Sum of even numbers in the range 1-{n} = {evenSum}")
# print(f"Sum of odd numbers in the range 1-{n} = {oddSum}")

# print(f"Factors of {n} are: ")
# for i in range(1, n+1):
#     if n % i == 0:
#         print(i)

# sumOfFactors = 0
# for i in range(1, n, 1):
#     if n % i == 0:
#         sumOfFactors += i

# if sumOfFactors == n:
#     print(f"{n} is a perfect number.")
# else:
#     print(f"{n} is not a perfect number.")


#prime or not
# if n < 2:
#     print(f"{n} is not a prime number")
# else:
#     for i in range(2, n):
#         if n % i == 0:
#             print(f"{n} is not a prime number.")
#             break
#     else:
#         print(f"{n} is a prime number.")

#Reverse a String

# str = "samtsirhC"
# resultStr = ""

# for i in range(len(str)-1, -1, -1):
#     resultStr += str[i]

# print(resultStr)

# str = "jingle"
# resultStr = ""

# for i in range(len(str)-1, -1, -1):
#     resultStr += str[i]

# if str == resultStr:
#     print(f"{str} is a palindrome.")
# else:
#     print(f"{str} is not a palindrome.")

st = ""
char = 0
dig = 0
spchr = 0

for ch in st:
    if ch.isalpha():
        char += 1
    elif ch.isdigit():
        dig += 1
    else:
        spchr += 1

print(f"Total alphabets = {char}")
print(f"Total digits = {dig}")
print(f"Total special characters = {spchr}")

