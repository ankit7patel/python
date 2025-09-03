

# Q--1
'''
def average(num1, num2, num3, num4, num5):
    avg = (num1 + num2 + num3 + num4 + num5) / 5
    msg = f"Average of the 5 numbers: {avg}"
    return msg

num1 = float(input("Enter no 1: "))
num2 = float(input("Enter no 2: "))
num3 = float(input("Enter no 3: "))
num4 = float(input("Enter no 4: "))
num5 = float(input("Enter no 5: "))

result = average(num1, num2, num3, num4, num5)
print(result)
'''


# Q--2

def factorial(n):
    result = 0
    for i in range(1, n+1):
        result *= i
    return result

result=int(input("enter a no "))
print(result)



