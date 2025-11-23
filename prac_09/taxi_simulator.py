from prac_09.taxi import Taxi
from prac_09.silver_service_taxi import SilverServiceTaxi


def choose_taxi(taxis):
    """Let the user choose a taxi from the list."""
    print("Taxis available:")
    for i, taxi in enumerate(taxis):
        print(f"{i} - {taxi}")

    choice = input("Choose taxi: ").strip()
    if not choice.isdigit():
        print("Invalid option")
        return None

    taxi_index = int(choice)
    if 0 <= taxi_index < len(taxis):
        print(f"You chose: {taxis[taxi_index]}")
        return taxis[taxi_index]
    else:
        print("Invalid taxi choice")
        return None

def main():
    taxis = [
        Taxi("Prius", 100),
        SilverServiceTaxi("Limo", 100, 2),
        SilverServiceTaxi("Hummer", 200, 4)
    ]

    current_taxi = None
    total_bill = 0
    program_running = True

    while program_running:
        print(f"\nBill to date: ${total_bill:.2f}")
        print("q)uit, c)hoose taxi, d)rive")
        choice = input(">>> ").strip().lower()

        if choice == "q":
            print(f"Total trip cost: ${total_bill:.2f}")
            print("Taxis are now:")
            for i, taxi in enumerate(taxis):
                print(f"{i} - {taxi}")
            program_running = False

        elif choice == "c":
            current_taxi = choose_taxi(taxis)

        elif choice == "d":
            if current_taxi is None:
                print("You need to choose a taxi before you can drive")
            else:
                distance_input = input("Drive how far? ").strip()
                try:
                    distance = float(distance_input)
                    current_taxi.start_fare()
                    current_taxi.drive(distance)
                    fare = current_taxi.get_fare()
                    total_bill += fare
                    print(f"Your {current_taxi.name} trip cost you ${fare:.2f}")
                except ValueError:
                    print("Invalid distance")

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()
