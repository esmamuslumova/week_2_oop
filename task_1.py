class ANIMAL():
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound
    def make_sound(self):
        return f"{self.name} says {self.sound}"
class DOG(ANIMAL):
    def __init__(self, name, special_sound):
        super().__init__(name, special_sound)
        self.special_sound = special_sound
    def make_sound(self):
        return f"The dog {self.name} says {self.special_sound}"
class CAT(ANIMAL):
    def __init__(self, name, special_sound):
        super().__init__(name, special_sound)
        self.special_sound = special_sound
    def make_sound(self):
        return f"The cat {self.name} says {self.special_sound}"
class BIRD(ANIMAL):
    def __init__(self, name, special_sound):
        super().__init__(name, special_sound)
        self.special_sound = special_sound
    def make_sound(self):
        return f"The bird {self.name} says {self.special_sound}"
class DUCK(ANIMAL):
    def __init__(self, name, special_sound):
        super().__init__(name, special_sound)
        self.special_sound = special_sound
    def make_sound(self):
        return f"The duck {self.name} says {self.special_sound}"

dog = DOG("Scooby", "Hav hav")
cat = CAT("Garfield", "Miyav")
bird = BIRD("Tweety", "Cik cik")
duck = DUCK("Donald", "Quack quack")

print(dog.make_sound())
print(cat.make_sound()) 
print(bird.make_sound())
print(duck.make_sound())
