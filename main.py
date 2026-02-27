# Write a program to create a class Parrot and perform the following tasks
# - Create a class variable species.
# Create a constructor that has instance variables - name and age.
# Create instance methods for this class named sing and dance, making them print a message.
# Create instances of class Parrot, passing arguments as well
# Print Class variable by accessing it
# Print Instance variables as well

class Parrot:

    species = "bird"
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sing(self):
        print("Parrot singing.")
    
    def dance(self):
        print("Parrot dancing.")

obj = Parrot("Charvik", 90)
print(obj.name)
print(obj.age)
obj.sing()
obj.dance()
print(obj.species)