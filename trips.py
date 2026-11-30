
from datetime import datetime
from travel_options import city_data


def create_trip():
    """Collect information and create a new trip."""

    print("\n========== CREATE A NEW TRIP ==========")

    # Display available destinations
    print("\nWhere would you like to travel?")
    print("\n========== AVAILABLE DESTINATIONS ==========")

    destinations = list(city_data.items())

    for number, (city, information) in enumerate(destinations, start=1):
        print(f"{number}. {city}, {information['state']}")

    # Let the user select a destination
    while True:
        try:
            choice = int(input("\nEnter the number of your destination: "))

            if 1 <= choice <= len(destinations):
                destination, information = destinations[choice - 1]
                state = information["state"]
                break

            print("Please select a number from the destination list.")

        except ValueError:
            print("Please enter a valid whole number.")

    print(f"\nYour destination: {destination}, {state}")

    # Get travel dates
    while True:
        start_date = input("Enter your start date (YYYY-MM-DD): ").strip()

        try:
            start = datetime.strptime(start_date, "%Y-%m-%d")
            break
        except ValueError:
            print("Please enter the date in YYYY-MM-DD format.")

    while True:
        end_date = input("Enter your return date (YYYY-MM-DD): ").strip()

        try:
            end = datetime.strptime(end_date, "%Y-%m-%d")

            if end <= start:
                print("Your return date must be after your start date.")
            else:
                break

        except ValueError:
            print("Please enter the date in YYYY-MM-DD format.")

    # Get number of travelers
    while True:
        try:
            travelers = int(input("How many people are traveling? "))

            if travelers > 0:
                break

            print("You must have at least one traveler.")

        except ValueError:
            print("Please enter a whole number.")

    # Get number of pets
    while True:
        try:
            pets = int(input("How many pets are traveling with you? "))

            if pets >= 0:
                break

            print("The number of pets cannot be negative.")

        except ValueError:
            print("Please enter a whole number.")

    # Get travel budget
    while True:
        try:
            budget = float(input("What is your total travel budget? $"))

            if budget >= 0:
                break

            print("Your budget cannot be negative.")

        except ValueError:
            print("Please enter a valid amount.")

    # Store all trip information
    trip = {
        "destination": destination,
        "state": state,
        "start_date": start_date,
        "end_date": end_date,
        "travelers": travelers,
        "pets": pets,
        "budget": budget,
        "selections": {
            "hotels": [],
            "restaurants": [],
            "attractions": [],
            "pet_hotels": []
        }
    }

    print("\nYour trip has been created successfully!")

    return trip



def add_option_to_trip(trip, category, option, quantity=1):
    """Add a selected travel option to a trip."""

    if category not in trip["selections"]:
        print("Invalid travel category.")
        return

    selected_option = option.copy()
    selected_option["quantity"] = quantity

    trip["selections"][category].append(selected_option)

    print(f"\n{option['name']} was added to your trip!")


def view_trip(trip):
    """Display the details of a trip."""

    if trip is None:
        print("\nNo trip has been created yet.")
        return

    print("\n========== YOUR TRIP DETAILS ==========")

    print(f"Destination: {trip['destination']}, {trip['state']}")
    print(f"Departure: {trip['start_date']}")
    print(f"Return: {trip['end_date']}")
    print(f"Travelers: {trip['travelers']}")
    print(f"Pets: {trip['pets']}")
    print(f"Budget: ${trip['budget']:.2f}")

    print("\n========== SELECTED OPTIONS ==========")

    category_names = {
        "hotels": "Hotels",
        "restaurants": "Restaurants",
        "attractions": "Attractions",
        "pet_hotels": "Pet Hotels"
    }

    for category, options in trip["selections"].items():

        print(f"\n{category_names[category]}:")

        if not options:
            print("  No options selected yet.")

        else:
            for option in options:
                print(
                    f"  {option['name']} - "
                    f"${option['price']:.2f} "
                    f"(Quantity: {option['quantity']})"
                )


