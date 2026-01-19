#deine the class example 
class Dog:
    #initialize the attributes
    def __init__(self, name, age):
        self.name = name
        self.age = age

    #method to simulate barking
    def bark(self):
        return f"{self.name} says Woof!"

    #method to get the dog's age in human years
    def get_human_years(self):
        return self.age * 7J
#creating an object of the Dog class
my_dog = Dog("Buddy", 3)
#accessing the attributes and methods
print(f"My dog's name is {my_dog.name} and he is {my_dog.age} years old.")
print(my_dog.bark())
print(f"My dog's age in human years is {my_dog.get_human_years()}.")
#another example of class and object
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        import math
        return math.pi * (self.radius ** 2)

    def circumference(self):
        import math
        return 2 * math.pi * self.radius
    
#creating an object of the Circle class
my_circle = Circle(5)
#accessing the attributes and methods
print(f"Circle with radius {my_circle.radius}")
print(f"Area of the circle: {my_circle.area()}")
print(f"Circumference of the circle: {my_circle.circumference()}")
