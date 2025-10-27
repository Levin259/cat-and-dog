class cat:
    def __init__ (self, name, age):
        self.name=name
        self.age=age
    def info(self):
        print("Hello! I am a cat! My name is {self.name} and I am {self.age} years old.")
    def make_sound(self):
        print("Meow")

class dog:
    def __init__ (self, name, age):
        self.name=name
        self.age=age
    def info(self):
        print("Hello! I am a dog! My name is {self.name} and I am {self.age} years old.")
    def make_sound(self):
        print("Bark")

cat1=cat("Meower", 2)
dog1=dog("Barkish", 1.5)

for animal in(cat1, dog1):
    animal.make_sound()
    animal.info()