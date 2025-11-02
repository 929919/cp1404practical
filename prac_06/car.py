"""CP1404/CP5632 Practical - Car class example."""
class Car:
    """Represent a Car object."""
    def __init__(self, fuel=0, name="Car"):
        """Initialise a Car instance.
        fuel: float, one unit of fuel drives one kilometre
        name: str, the name of the car
        """
        self.fuel = fuel
        self._odometer = 0
        self.name = name

    def add_fuel(self, amount):
        """Add amount to the car's fuel."""
        self.fuel += amount
