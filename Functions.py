#define the simple function
def greet(name):
    return f"Hello, {name}!"
print(greet("Rohan"))
#function with default parameter
def greet_user(name="Guest"):
    return f"Welcome, {name}!"
print(greet_user())
print(greet_user("Kunal"))
#function with multiple parameters
def add_numbers(a, b):
    return a + b
print(add_numbers(5, 10))
print(add_numbers(-3, 7))
#function with variable number of arguments
def multiply(*args):
    result = 1
    for num in args:
        result *= num
    return result
print(multiply(2, 3))
print(multiply(1, 4, 5, 6))
#TAKING THE INPUT FROM THE USER AND PRINTING THE FACTORIAL USING FUNCTION
def buddy(name):
    message="hii "+name
    return message
name=input("Enter your name:")
print(buddy(name))
def add():  
    a = 40  
    b = 30  
    c = a+b  
    return c  

print("The sum is:", add())
#simple program for the calculate the loan interest
def calculate_interest(principal, rate, time):
    interest = (principal * rate * time) / 100
    return interest
p = float(input("Enter the principal amount: "))
r = float(input("Enter the rate of interest: "))
t = float(input("Enter the time in years: "))
interest = calculate_interest(p, r, t)
print(f"The interest is: {interest}")

