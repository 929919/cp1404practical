"""
CP1404/CP5632 Practical
Testing code using assert and doctest
"""

import doctest
from prac_06.car import Car


def repeat_string(s, n):
    """Repeat string s, n times, with spaces in between.
    >>> repeat_string("hi", 2)
    'hi hi'
    >>> repeat_string("Python", 1)
    'Python'
    """
    return " ".join([s] * n)


def is_long_word(word, length=5):
    """
    Determine if the word is as long or longer than the length passed in
    >>> is_long_word("not")
    False
    >>> is_long_word("supercalifrag")
    True
    >>> is_long_word("Python", 6)
    True
    """
    return len(word) >= length


def format_phrase(phrase):
    """
    Format a phrase as a sentence: capitalized and ending with a single full stop.
    >>> format_phrase("hello")
    'Hello.'
    >>> format_phrase("It is an ex parrot.")
    'It is an ex parrot.'
    >>> format_phrase("this is fun")
    'This is fun.'
    """
    phrase = phrase.strip().capitalize()
    if not phrase.endswith('.'):
        phrase += '.'
    return phrase


def run_tests():
    """Run the tests on the functions."""
    # Test repeat_string
    assert repeat_string("Python", 1) == "Python"
    assert repeat_string("hi", 2) == "hi hi"

    # Test Car's odometer
    car = Car()
    assert car._odometer == 0, "Car does not set odometer correctly"

    # Test Car's fuel (default and passed-in)
    car_default = Car()
    assert car_default.fuel == 0, "Car default fuel incorrect"
    car_custom = Car(fuel=10)
    assert car_custom.fuel == 10, "Car custom fuel incorrect"


if __name__ == "__main__":
    run_tests()
    doctest.testmod()
