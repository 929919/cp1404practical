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


def load_guitars():
    """Load guitars from a CSV file and return a list of Guitar objects."""
    guitars = []
    with open(FILENAME, "r") as file:
        for line in file:
            name, year, cost = line.strip().split(",")
            guitars.append(Guitar(name, int(year), float(cost)))
    return guitars


def display_guitars(guitars):
    """Display all guitars in the list."""
    print("\nThese are my guitars:")
    for i, guitar in enumerate(guitars, 1):
        vintage_string = " (vintage)" if guitar.is_vintage() else ""
        print(
            f"Guitar {i}: {guitar.name:>20} ({guitar.year}), "
            f"worth ${guitar.cost:10,.2f}{vintage_string}"
        )


def add_guitars(guitars):
    """Allow user to add new guitars."""
    print("\nAdd new guitars (leave name empty to finish):")

    name = input("Guitar name: ")
    while name != "":
        year = int(input("Year: "))
        cost = float(input("Cost: $"))
        guitars.append(Guitar(name, year, cost))
        name = input("Guitar name: ")


def save_guitars(guitars):
    """Save all guitars to the CSV file."""
    with open(FILENAME, "w") as file:
        for guitar in guitars:
            file.write(f"{guitar.name},{guitar.year},{guitar.cost}\n")
    print("\nGuitars saved to file.")


if __name__ == "__main__":
    main()
