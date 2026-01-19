#simple if statement
num = 10
if num > 5:
    print(f"{num} is greater than 5")
# if-else statement
num = 3
if num % 2 == 0:
    print(f"{num} is even")
else:
    print(f"{num} is odd")
# if-elif-else statement
marks = 85
if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
else:
    print("Grade: F")
# nested if statement
num = 15
if num > 0:
    if num % 2 == 0:
        print(f"{num} is a positive even number")
    else:
        print(f"{num} is a positive odd number")
else:
    print(f"{num} is not a positive number")
# the program to find the largest of three numbers
a =int(input("Enter first number: "))
b =int(input("Enter second number: "))
c =int(input("Enter third number: "))
if (a >= b) and (a >= c):
    largest = a
elif (b >= a) and (b >= c):
    largest = b
else:
    largest = c
print(f"The largest number is: {largest}")
# check if a year is a leap year
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")
#simple for loop to print numbers from 1 to 5
for i in range(1, 6):
    print(i)
# for loop to iterate through a list
fruits = ['apple', 'banana', 'cherry']
for fruit in fruits:
    print(fruit)
#for loop thorugh a dictionary
student = {'name': 'King', 'age': 20, 'grade': 'A'}
for key in student:
    print(f"{key}: {student[key]}")
#for iterate throgh string 
for char in "Hello":
    print(char)
#using the for between the range with the step value
for i in range(0, 11, 2):
    print(i)
#use enumerate in for loop
colors = ['red', 'green', 'blue']
for index, color in enumerate(colors):
    print(index, color)
#using if else condition in for loop
for i in range(1, 11):
    if i % 2 == 0:
        print(f"{i} is even")
    else:
        print(f"{i} is odd")
#using the break and continue statement in for loop
for i in range(1, 11):
    if i == 5:
        print("Breaking the loop at i =", i)
        break
    print(i)
print("-------------")
for i in range(1, 11):
    if i == 5:
        print("Skipping the iteration at i =", i)
        continue
    print(i)    

#craete a program for the table of user input number
num = int(input("Enter a number to print its multiplication table: "))
print(f"Multiplication table of {num}:")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
# For loop inside for loop

adj = ["red", "big", "tasty"] #outer loop  
fruits = ["apple", "banana", "cherry"] #inner loop 

for x in adj:
  for y in fruits:
    print(x, y)

#the program for the asterisk pattern
rows = 5
for i in range(1, rows + 1):
    for j in range(i):
        print("*", end=" ")
    print("")
#the program for the reverse asterisk pattern
rows = 5
for i in range(rows, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print("")
# the program for the pyramid asterisk pattern for user input
rows = int(input("Enter the number of rows for the pyramid pattern: "))
for i in range(rows):
    print(" " * (rows - i - 1) + "* " * (i + 1))



#simple while loop to print numbers from 1 to 5
i = 1
while i <= 5:
    print(i)
    i += 1
# while loop to iterate through a list
fruits = ['apple', 'banana', 'cherry']
i = 0
while i < len(fruits):
    print(fruits[i])
    i += 1
# while loop with else
count = 1
while count <= 5:
    print(count)
    count += 1
else:
    print("Counting completed!")
# using break and continue in while loop
i = 1
while i <= 10:
    if i == 6:
        print("Breaking the loop at i =", i)
        break
    print(i)
    i += 1
print("-------------")
i = 1
while i <= 10:
    if i == 6:
        print("Skipping the iteration at i =", i)
        i += 1
        continue
    print(i)
    i += 1
# program to calculate the factorial of a number using while loop
num = int(input("Enter a number to calculate its factorial: "))
factorial = 1
i = 1
while i <= num:
    factorial *= i
    i += 1
print(f"The factorial of {num} is: {factorial}")
#program for the encounter the letter
text = input("Enter a string: ")
letter_to_find = input("Enter a letter to find: ")  
index = 0
found = False
while index < len(text):
    if text[index] == letter_to_find:
        print(f"Letter '{letter_to_find}' found at index {index}")
        found = True
        break
    index += 1
if not found:
    print(f"Letter '{letter_to_find}' not found in the string")
# program to print Fibonacci series using while loop
n = int(input("Enter the number of terms in Fibonacci series: "))
a, b = 0, 1
count = 0
while count < n:
    print(a, end=' ')
    a, b = b, a + b
    count += 1
print()


           