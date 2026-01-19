# variables and the data types 
A="Hello World!"
b=2
c=3.6
print(A)
print(b)
print(c)
print((type(A)))
print((type(b)))
print((type(c)))
val =True
print(val)
print((type(val)))
print("This is engine room")
# the operation perform on the strings 
test="The Pune is the city of the education and the culture ."
print(test)
# the length of the string 
print(len(test))
#the printing the specific index value 
print(test[10])
print(test[25])
# the printing the specific range of the string is also known as slicing 
print(test[0:10])
print(test[11:30])
print(test[10:25])
# The printing in the upper case and the lower case
print(test.upper())
print(test.lower())
# the replacing the string value
print(test.replace("Pune","Mumbai"))
# the splitting the string
print(test.split(" "))
# the counting the specific word in the string
print(test.count("the"))
print(test.find("city"))
# the checking the specific word in the string
print("Pune" in test)
# the concatenation of the strings
first = 'Elon'
last = 'Musk'
name = first + last
print(name)
print(first + " " + last)
print(first + " " + last + " is the CEO of " + "Tesla")
# Let's store the result of about command in a variable and see the data type of that new variable

output = test.split(' ')
print(output)
print(type(output))
# Another way to do the same 


name = '{}{}'.format(first, last)
print(name)

name = '{} {}'.format(first, last)
print(name)

name = '  {}     {}  '.format(first, last)
print(name)

name = '  {}     {}  '.format(last, first)
print(name)
# Yet another way to do the same (short and sweet)
# This is called 'f string'. Simply pass the variable name inside f'' within {}

name = f'{first}{last}'
print(name)
#performing operation in the interger and the float
n1=20
n2=30.5
print(n1)
print(n2)
print(type(n2))
print(type(n1))

#the user input 
name =input("enter your name: ")
print("hello" +name+ " Welcome to python programming world ")
# perform the various operation on the user input string
text = input('Enter some text    ->')    # Pass any text
print(text.upper())
print(text.title())
print(text.find('e'))
print(text.count('e'))
print(text.replace('e','z'))
print(len(text))
# The arithmetic operations
print(n1+n2)
print(n2-n1)
print(n1*n2)
print(n2/n1)
print(n2//n1)
print(n2**n1)
print(n2%n1)
#the operator precedence
print(5 * 4 + 1)          
print(1 + 5 * 4)        
print(5 * (4 + 1) )    # Parentheses have the highest precedence
#comparision operators
print(5 > 3)
print(5 < 3)
print(5 >= 5)
print(3 <= 5)
print(5 == 5)
print(5 != 3)
#logical operators
print((5 > 3) and (3 < 5))
print((5 > 3) or (3 > 5))
print(not(5 > 3))
print(not(3 > 5))
#short hand operators
x = 5
x += 3
print(x)
x -= 2
print(x)
x *= 4
print(x)
x /= 2
print(x)
x %= 3
print(x)
x **= 2
print(x)
x //= 3
print(x)
#type Casting
a = "5"
b = 3
print(a + str(b))   # Concatenation
print(int(a) + b)   # Addition
print(float(a) + b) # Addition
#type conversion
x = 5           # int
y = 3.6         # float
z = "2"         # str
a = float(x)    # int to float
b = int(y)      # float to int
c = int(z)      # str to int
# if else condition
num = int(input("Enter a number: "))
if num % 2 == 0:
    print(f"{num} is an even number.")
else:
    print(f"{num} is an odd number.")

# multiple if else => use elif
 
height = 176
if height < 140:
    print('too short')
elif height < 180:
    print('height is ok')
else:
    print('too tall')



