"""Band class for CP1404 with client program"""

from musician import Musician
from guitar import Guitar


class Band:
    """Band class representing a band that has musicians (association)."""

    def __init__(self, name):
        """Construct a Band with a name and an empty list of musicians."""
        self.name = name
        self.musicians = []
