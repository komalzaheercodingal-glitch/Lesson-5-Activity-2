# Write a Python program that finds the factorial of a number using recursion and returns the result. (Example - If number = 5, factorial = 5*4*3*2*1 = 120)

def factorial(num):
    if num == 1:
        return num
    else:
        return num*factorial(num - 1)
    
num = int(input("Enter a number for Factorial : "))

print("The factorial of the number is : ", factorial(num))