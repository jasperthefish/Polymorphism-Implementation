# Write a program to create two classes Dog and Cat, with the same attributes - (name and age) and methods - (info and make_sound). 
# Create different objects for each class and pass the parameters. 
# Showcase the concept of polymorphism in this program.

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def info(self):
        print(self.name, self.age)
    def make_sound(self):
        print("Dogs bark.")

class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def info(self):
        print(self.name, self.age)
    def make_sound(self):
        print("Cats meow.")



dog1 = Dog("James", 1)
dog1.info()
dog1.make_sound()

cat1 = Cat("Millie", 2)
cat1.info()
cat1.make_sound()