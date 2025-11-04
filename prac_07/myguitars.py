"""CP1404 Practical - More Guitars!"""

from guitar import Guitar

FILENAME = "guitars.csv"


def main():
    """Main function to load, sort, and display guitars."""
    guitars = load_guitars()
    print("\nOriginal list of guitars:")
    display_guitars(guitars)

    guitars.sort()
    print("\nSorted guitars (oldest to newest):")
    display_guitars(guitars)

    add_guitars(guitars)
    save_guitars(guitars)
