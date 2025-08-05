# Assignment 1: Design Your Own Class - Superhero Example

class Superhero:
    def __init__(self, name, superpower, city, secret_identity):
        self.name = name
        self.superpower = superpower
        self.city = city
        self.__secret_identity = secret_identity  # Private attribute

    def introduce(self):
        print(f"I am {self.name}, protector of {self.city}!")

    def save_the_day(self):
        print(f"{self.name} uses {self.superpower} to save the day! 💥")

    def reveal_identity(self):
        print(f"My secret identity is {self.__secret_identity}")

class Sidekick(Superhero):
    def save_the_day(self):
        print(f"{self.name} helps the hero and uses {self.superpower}! 🦸‍♂️")

# Testing
hero = Superhero("ThunderStrike", "Lightning Speed", "Metropolis", "John Storm")
sidekick = Sidekick("FlashKid", "Super Jump", "Metropolis", "Tim Sparks")

hero.introduce()
hero.save_the_day()
hero.reveal_identity()

sidekick.introduce()
sidekick.save_the_day()
