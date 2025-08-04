import random

class Person:
    def __init__(self):
        self.age = 0
        self.health = 100
        self.money = 0
        self.happiness = 50

    def year_passes(self):
        self.age += 1
        choice = input("Choose: work or rest? ").lower()
        if choice == "work":
            self.money += random.randint(30, 70)
            self.health -= random.randint(5, 15)
            self.happiness -= random.randint(5, 10)
            print("You worked hard this year.")
        elif choice == "rest":
            self.health += random.randint(5, 15)
            self.happiness += random.randint(5, 10)
            print("You took it easy this year.")
        else:
            print("Invalid choice, nothing happened.")
        # Random event
        event = random.choice(["good", "bad", "neutral"])
        if event == "good":
            self.money += 50
            self.happiness += 10
            print("Good event: You found some extra money!")
        elif event == "bad":
            self.health -= 10
            self.happiness -= 10
            print("Bad event: You had an accident.")
        else:
            print("A neutral year passes.")
        # Age effects
        if self.age > 60:
            self.health -= 5
            print("Aging is taking its toll.")

def main():
    print("Welcome to Modest Life Sim!")
    person = Person()
    while person.health > 0 and person.age < 100:
        print("\n--- Year {} ---".format(person.age + 1))
        person.year_passes()
        print("Status: Age {}, Health {}, Money {}, Happiness {}".format(
            person.age, person.health, person.money, person.happiness
        ))
        input("Press enter to continue...")
    if person.health <= 0:
        print("Your character has passed away at age {}.".format(person.age))
    else:
        print("Your character reached 100 years old!")

if __name__ == "__main__":
    main() 