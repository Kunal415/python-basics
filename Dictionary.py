# Example of the dictionary in Python
my_dict = {'name': 'Rohan', 'age': 22, 'city': 'Pune'}
print(my_dict)
print(type(my_dict))
# Accessing elements in a dictionary using keys
print(my_dict['name'])  # Output: Rohan
print(my_dict.get('age'))  # Output: 22
# Adding a new key-value pair to the dictionary
my_dict['profession'] = ' Software Engineer' 
print(my_dict)
# Modifying an existing value in the dictionary
my_dict['age'] = 23
print(my_dict)
# Removing a key-value pair from the dictionary
del my_dict['city']
print(my_dict)
#len function on a dictionary
print(len(my_dict))  # Output: 3
# Iterating through a dictionary
for key in my_dict:
    print(key, my_dict[key])
# Another way to iterate through a dictionary
for key, value in my_dict.items():
    print(key, value)
# Checking if a key exists in the dictionary
print('name' in my_dict)  # Output: True
print('city' in my_dict)  # Output: False
# Getting all keys and values from the dictionary
print(my_dict.keys())
print(my_dict.values())
print(my_dict.items())

# Clearing all items from the dictionary
my_dict.clear()
print(my_dict)  # Output: {}
# Deleting the dictionary
del my_dict
#trying for now the nested dictionary
nested_dict = {
    'person1': {'name': 'Krushna', 'age': 23},
    'person2': {'name': 'Rohan', 'age': 22}
}
print(nested_dict)
print(nested_dict['person1']['name'])  # Output: Krushna
print(nested_dict['person2']['age'])   # Output: 22
# Adding a new nested dictionary
nested_dict['person3'] = {'name': 'Kaustubh', 'age': 25}
print(nested_dict)
# Modifying a value in the nested dictionary
nested_dict['person1']['age'] = 24
print(nested_dict)
#iterating through the nested dictionary
for person, details in nested_dict.items():
    print(person, details)
