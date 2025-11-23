"""Band class for CP1404 with client program"""

from musician import Musician
from guitar import Guitar


class Band:
    """Band class representing a band that has musicians (association)."""

    def __init__(self, name):
        """Construct a Band with a name and an empty list of musicians."""
        self.name = name
        self.musicians = []

    def __str__(self):
        """Return a string representation of a Band."""
        return f"{self.name} ({', '.join(str(musician) for musician in self.musicians)})"

    def add(self, musician):
        """Add a musician to the band."""
        self.musicians.append(musician)

    def play(self):
        """Make each musician play their first instrument (or say they need one)."""
        for musician in self.musicians:
            print(musician.play())

# ===== CLIENT PROGRAM =====
if __name__ == '__main__':
    band = Band("Extreme")

    # Nuno
    nuno = Musician("Nuno Bettencourt")
    nuno.add(Guitar("Washburn N4", 1990, 2499.95))
    nuno.add(Guitar("Takamine acoustic", 1986, 1200.0))
    band.add(nuno)

    # Gary (no instruments)
    band.add(Musician("Gary Cherone"))

    # Pat
    pat = Musician("Pat Badger")
    pat.add(Guitar("Mouradian CS-74 Bass", 2009, 1500.0))
    band.add(pat)

    # Kevin (no instruments)
    band.add(Musician("Kevin Figueiredo"))

    # Print band and play music
    print("band (str)")
    print(band)
    print("band.play()")
    band.play()