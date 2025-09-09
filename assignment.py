# -------------------------------
# Assignment 1: Design Your Own Class
# -------------------------------

# Parent Class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        # Attributes
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery

    # Method
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")

    def charge(self):
        self.battery = 100
        print(f"{self.brand} {self.model} is fully charged 🔋")


# Child Class (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, gpu):
        super().__init__(brand, model, storage, battery)  # Inherit attributes
        self.gpu = gpu

    # Overriding method (Polymorphism)
    def charge(self):
        self.battery = 100
        print(f"{self.brand} {self.model} (Gaming) charges super fast ⚡")

    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} 🎮")


# Create Objects
phone1 = Smartphone("Samsung", "Galaxy S24", "256GB", 70)
phone2 = GamingPhone("Asus", "ROG Phone 8", "512GB", 50, "Adreno GPU")

# Test Methods
phone1.call("0723456789")
phone1.charge()

phone2.play_game("Call of Duty")
phone2.charge()


# -------------------------------
# Activity 2: Polymorphism Challenge
# -------------------------------

class Animal:
    def move(self):
        print("This animal is moving...")

class Dog(Animal):
    def move(self):
        print("The dog is running 🐕")

class Bird(Animal):
    def move(self):
        print("The bird is flying 🐦")

class Fish(Animal):
    def move(self):
        print("The fish is swimming 🐟")


# Polymorphism in action
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()
