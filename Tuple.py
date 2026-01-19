# Defining the tuple with the parantheses and separating the values with commas
my_tuple = (1, 2, 3, 4, 5,89,46,45)
print(my_tuple)
print(type(my_tuple))
# Accessing elements in a tuple using indexing
print(my_tuple[0])  # Output: 1
print(my_tuple[3])  # Output: 4
print(my_tuple[-1]) # Output: 45
# Slicing a tuple
print(my_tuple[1:4])  # Output: (2, 3, 4)
print(my_tuple[-4:-1])  # Output: (4, 5, 89)
# Tuple unpacking
a, b, c, d, e,f,g,h = my_tuple
print(a)  # Output: 1
# the tuple is define duplicate values
dup_tuple = (1, 2, 2, 3, 4, 4, 5)
print(dup_tuple)
# len function on a tuple
print(len(my_tuple))  # Output: 8
# using the for loop to iterate through a tuple
for item in my_tuple:
    print(item)
# now printing with index value
for i in range(len(my_tuple)):
    print(i, my_tuple[i])
# Concatenation of tuples
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
combined_tuple = tuple1 + tuple2
print(combined_tuple)  # Output: (1, 2, 3, 4, 5, 6)
#add the another tuple to existing tuple
tuple1 += (7, 8, 9)
print(tuple1)
#deleting a tuple
del tuple2
#number of data types in tuple 
mixed_tuple = (1, "hello", 3.14, True)
print(mixed_tuple)
print(type(mixed_tuple))
#single element tuple and the type checking
new = ('50')              # this will be treated as string
print(type(new))

print('-----------------------------')

new1 = ('50',)            # this will be treated as tuple
print(type(new1))