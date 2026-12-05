import json
import os

from trips import create_trip, add_option_to_trip, view_trip
from travel_options import display_destinations, display_options
from budget import display_budget


SAVED_TRIPS_FILE = "saved_trips.json"


def load_saved_trips():
    """Load previously saved trips."""

    if not os.path.exists(SAVED_TRIPS_FILE):
        return []

    try:
        with open(SAVED_TRIPS_FILE, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_trips(saved_trips):
    """Save trips to the JSON file."""

    with open(SAVED_TRIPS_FILE, "w") as file:
        json.dump(saved_trips, file, indent=4)

    print("\nYour trips have been saved!")


def save_current_trip(trip, saved_trips):
    """Save the current trip."""

    if trip is None:
        print("\nPlease create a trip first.")
        return

    saved_trips.append(trip)
    save_trips(saved_trips)



def explore_options(trip):
    """Allow users to browse and select travel options."""

    if trip is None:
        print("\nPlease create a trip first.")
        return

    destination = trip["destination"]

    while True:
        print("\n========== EXPLORE TRAVEL OPTIONS ==========")
        print(f"Destination: {destination}, {trip['state']}")

        print("\n1. Hotels")
        print("2. Restaurants")
        print("3. Attractions")
        print("4. Pet Hotels")
        print("5. Return to Main Menu")

        choice = input("\nChoose a category: ").strip()

        categories = {
            "1": "hotels",
            "2": "restaurants",
            "3": "attractions",
            "4": "pet_hotels"
        }

        if choice == "5":
            return

        if choice not in categories:
            print("\nInvalid selection. Please choose 1-5.")
            continue

        category = categories[choice]

        if category == "pet_hotels" and trip["pets"] == 0:
            print("\nYou did not include any pets in your trip.")
            continue

        options = display_options(category, destination)

        if not options:
            continue

        try:
            selection = int(
                input("\nChoose an option number (or return number): ")
            )

            if selection == len(options) + 1:
                continue

            if selection < 1 or selection > len(options):
                print("\nInvalid option number.")
                continue

            selected_option = options[selection - 1]

            if category == "hotels":
                quantity = int(input("How many rooms? "))

            elif category == "pet_hotels":
                quantity = int(input("How many pet boarding bookings? "))

            elif category == "restaurants":
                quantity = int(input("How many meals per traveler? "))

            else:
                quantity = int(input("How many attraction visits? "))

            if quantity <= 0:
                print("\nPlease enter a number greater than zero.")
                continue

            add_option_to_trip(
                trip, category, selected_option, quantity
            )

        except ValueError:
            print("\nPlease enter a valid whole number.")


def view_saved_trips(saved_trips):
    """Display all saved trips."""

    print("\n========== SAVED TRIPS ==========")

    if not saved_trips:
        print("You do not have any saved trips yet.")
        return

    for index, trip in enumerate(saved_trips, start=1):
        print(
            f"{index}. {trip['destination']}, {trip['state']} "
            f"({trip['start_date']} to {trip['end_date']})"
        )

    choice = input(
        "\nEnter a trip number to open it, or press Enter to return: "
    ).strip()

    if choice == "":
        return

    try:
        trip_number = int(choice)

        if 1 <= trip_number <= len(saved_trips):
            selected_trip = saved_trips[trip_number - 1]

            print("\nOpening saved trip...")
            view_trip(selected_trip)

            return selected_trip

        else:
            print("\nInvalid trip number.")

    except ValueError:
        print("\nPlease enter a valid number.")

    return None


def main():
    """Run the TravelMate program."""

    saved_trips = load_saved_trips()
    current_trip = None

    print("\n===================================")
    print("       WELCOME TO TRAVELMATE")
    print("===================================")

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Create a New Trip")
        print("2. Explore Travel Options")
        print("3. View Trip Details")
        print("4. View Trip Budget")
        print("5. Save Current Trip")
        print("6. View Saved Trips")
        print("7. View Available Destinations")
        print("8. Exit TravelMate")

        choice = input("\nWhat would you like to do? ").strip()

        if choice == "1":
            current_trip = create_trip()

        elif choice == "2":
            explore_options(current_trip)

        elif choice == "3":
            view_trip(current_trip)

        elif choice == "4":
            display_budget(current_trip)

        elif choice == "5":
            save_current_trip(current_trip, saved_trips)

        elif choice == "6":
            opened_trip = view_saved_trips(saved_trips)

            if opened_trip is not None:
                current_trip = opened_trip

        elif choice == "7":
            display_destinations()

        elif choice == "8":
            print("\nThank you for using TravelMate!")
            print("Happy travels!")
            break

        else:
            print("\nInvalid selection. Please choose 1-8.")

if __name__ == "__main__":
    from gui import run_app
    run_app()
