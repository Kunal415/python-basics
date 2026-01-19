# Slicing a list to get a subset of elements
fruits=['apple', 'banana', 'cherry', 'orange', 'kiwi', 'mango']
print(fruits[1:4])  # Output: ['banana', 'cherry', 'orange']
# Accessing elements using negative indexing
print(fruits[-4:-1])  # Output: ['cherry', 'orange', 'kiwi']
# Modifying elements in a list
fruits[2] = 'pear'
print(fruits)  
print(len(fruits))  
# min and max functions on a list
numbers = [10, 5, 8, 3, 15]
print(min(numbers))  # Output: 3
print(max(numbers))  # Output: 15
# Adding elements to a list
fruits.append('grape')
print(fruits)
fruits.insert(1, 'blueberry')
print(fruits)
fruits.extend(['watermelon', 'papaya'])
print(fruits)
# Removing elements from a list
fruits.remove('kiwi')
print(fruits)
#iterating through a list
country=['USA', 'Canada', 'Germany', 'France','India']
for c in country:
    print(c)
#print the i am in loop statement in country list also vice versa
for c in country:
  print(c)
print('Now I am outside the for loop')

print('-------------')

for c in country:
  print(c)
  print('Now I am inside the for loop')


#print the every elememt of country name length 
for c in country:
    print(c,len(c))
# in the upper and lower case
for c in country:
    print(c.upper(),c.lower())
#the list is printing with the index value
for i in range(len(country)):
    print(i,country[i])
# the cube of the number
numbers=[1,2,3,4,5,6,7,8,9,10]
for n in numbers:
    print(n,n**3)  
cubes = []  
# the cube of the number with the appending the list  
for i in range(5):       
  print("i = ", i)
  cubes.append(i ** 3)
  print("Number appended (i ** 3) = ", i ** 3)
  print("Current status of cubes list = ", cubes)
print()
print('Outside for loop')
print(cubes)
#Nested lists and accessing elements
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(matrix[0])        # Output: [1, 2, 3]
print(matrix[1][1])     # Output: 5
print(matrix[2][0])     # Output: 7
print(type(matrix))     # Output: <class 'list'>
#checking the elemment data type in list
mixed_list = [1, "hello", 3.14, True]
for item in mixed_list:
    print(item, type(item))


