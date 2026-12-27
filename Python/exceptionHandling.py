num = int(input("Please enter a number: "))

try:
    print(10/num)
except Exception as e:
    print(f"The exception is {e}")

print("Division done!")
print("Program continues...")