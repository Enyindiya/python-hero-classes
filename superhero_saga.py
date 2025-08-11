class Superhero:
    """
    A base class representing a Superhero.
    This class has a constructor, attributes, and methods for basic actions.
    """
    def __init__(self, name, alter_ego, power):
        """
        Initializes a Superhero object with a unique name, secret identity, and power.
        """
        self.name = name
        self.alter_ego = alter_ego
        self.power = power
        print(f"A new hero has arrived: {self.name}!")

    def use_power(self):
        """
        A method to demonstrate the superhero's unique power.
        """
        print(f"{self.name} uses their incredible power of {self.power}!")

    def move(self):
        """
        Polymorphism Challenge: A generic move action for a superhero.
        """
        print(f"{self.name} is running to the scene!")

# --- Inheritance Layer ---
class FlyingHero(Superhero):
    """
    A subclass that inherits from Superhero.
    It adds a unique attribute (flight_speed) and a specific method (fly).
    """
    def __init__(self, name, alter_ego, power, flight_speed):
        # Call the constructor of the parent class to initialize common attributes.
        super().__init__(name, alter_ego, power)
        self.flight_speed = flight_speed
        print(f" {self.name} is a flying hero with a speed of {self.flight_speed} mph.")

    def fly(self):
        """
        A method unique to flying heroes.
        """
        print(f"{self.name} is soaring through the sky at {self.flight_speed} mph!")

    # --- Polymorphism Challenge: Overriding the move() method ---
    def move(self):
        """
        Polymorphism Challenge: A specific move action for a flying hero.
        This method overrides the generic move() from the parent class.
        """
        print(f"{self.name} is flying to the rescue! ✈️")

# --- Activity 2: Polymorphism Demonstration ---
def demonstrate_polymorphism(heroes):
    """
    Takes a list of hero objects and calls the 'move()' method on each.
    This shows how the same method call can produce different results
    depending on the object's class.
    """
    print("\n--- Polymorphism Challenge: Heroes on the move! ---")
    for hero in heroes:
        hero.move()

# Main program execution block.
if __name__ == "__main__":
    # Create instances (objects) of our classes.
    hero_a = Superhero(name="Captain Courage", alter_ego="John Smith", power="Super Strength")
    hero_b = FlyingHero(name="Sky Guardian", alter_ego="Jane Doe", power="Wind Control", flight_speed=500)
    
    # Use the methods of the objects.
    print("\n--- Using individual hero methods ---")
    hero_a.use_power()
    hero_b.fly()

    # Create a list of the hero objects.
    hero_team = [hero_a, hero_b]
    
    # Demonstrate polymorphism by calling the same 'move()' method on each object.
    demonstrate_polymorphism(hero_team)

