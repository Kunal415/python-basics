#the simple package 
import math
def calculate_square_root(number):
    return math.sqrt(number)
#using specific functions
from math import pi
print(f"The value of pi is: {pi}")
from math import factorial
num = 5
print(f"The factorial of {num} is: {factorial(num)}")
#using pow
from math import pow
base = 2
exponent = 3
print(f"{base} raised to the power of {exponent} is: {pow(base, exponent)}")
#using gcd from math module
from math import gcd
a = 48
b = 18
print(f"The GCD of {a} and {b} is: {gcd(a, b)}")
#using lcm
from math import lcm
a = 12
b = 15
print(f"The LCM of {a} and {b} is: {lcm(a, b)}")
#using isqrt from math module
from math import isqrt
num = 16
print(f"The integer square root of {num} is: {isqrt(num)}") 
#using datetime module
import datetime
current_date = datetime.date.today()
print(f"Today's date is: {current_date}")
current_time = datetime.datetime.now().time()
print(f"Current time is: {current_time}")
current_datetime = datetime.datetime.now()
print(f"Current date and time is: {current_datetime}")
from datetime import timedelta
delta = timedelta(days=5, hours=3)
new_datetime = current_datetime + delta
print(f"Date and time after adding 5 days and 3 hours: {new_datetime}")
#using random module
import random
random_number = random.randint(1, 100)
print(f"Random number between 1 and 100: {random_number}")
random_float = random.uniform(1.0, 10.0)
print(f"Random float between 1.0 and 10.0: {random_float}")