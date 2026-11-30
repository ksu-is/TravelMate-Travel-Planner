
def calculate_trip_cost(trip):
    """Calculate the total cost of all selected trip options."""

    # Calculate the number of nights
    from datetime import datetime

    start = datetime.strptime(trip["start_date"], "%Y-%m-%d")
    end = datetime.strptime(trip["end_date"], "%Y-%m-%d")

    nights = (end - start).days

    travelers = trip["travelers"]
    pets = trip["pets"]

    # Keep track of each expense category
    hotel_cost = 0
    restaurant_cost = 0
    attraction_cost = 0
    pet_hotel_cost = 0

    # Calculate hotel expenses
    for hotel in trip["selections"]["hotels"]:
        hotel_cost += hotel["price"] * nights * hotel["quantity"]

    # Calculate restaurant expenses
    for restaurant in trip["selections"]["restaurants"]:
        restaurant_cost += (
            restaurant["price"] * travelers * restaurant["quantity"]
        )

    # Calculate attraction expenses
    for attraction in trip["selections"]["attractions"]:
        attraction_cost += (
            attraction["price"] * travelers * attraction["quantity"]
        )

    # Calculate pet hotel expenses
    for pet_hotel in trip["selections"]["pet_hotels"]:
        pet_hotel_cost += (
            pet_hotel["price"] * nights * pets * pet_hotel["quantity"]
        )

    # Calculate total expenses
    total_cost = (
        hotel_cost
        + restaurant_cost
        + attraction_cost
        + pet_hotel_cost
    )

    # Calculate remaining budget
    remaining_budget = trip["budget"] - total_cost

    # Return all calculations
    return {
        "hotel_cost": hotel_cost,
        "restaurant_cost": restaurant_cost,
        "attraction_cost": attraction_cost,
        "pet_hotel_cost": pet_hotel_cost,
        "total_cost": total_cost,
        "remaining_budget": remaining_budget
    }


def display_budget(trip):
    """Display a detailed breakdown of the trip budget."""

    if trip is None:
        print("\nPlease create a trip first.")
        return

    expenses = calculate_trip_cost(trip)

    print("\n========== TRAVELMATE BUDGET ==========")

    print(f"Destination: {trip['destination']}, {trip['state']}")
    print(f"Number of Travelers: {trip['travelers']}")
    print(f"Number of Pets: {trip['pets']}")

    print("\n---------- EXPENSE BREAKDOWN ----------")

    print(f"Hotels: ${expenses['hotel_cost']:.2f}")
    print(f"Restaurants: ${expenses['restaurant_cost']:.2f}")
    print(f"Attractions: ${expenses['attraction_cost']:.2f}")
    print(f"Pet Hotels: ${expenses['pet_hotel_cost']:.2f}")

    print("\n---------- TOTAL ----------")

    print(f"Total Budget: ${trip['budget']:.2f}")
    print(f"Total Expenses: ${expenses['total_cost']:.2f}")

    print(f"Remaining Budget: ${expenses['remaining_budget']:.2f}")

    # Check whether the trip is within budget
    if expenses["remaining_budget"] > 0:
        print("\nYour trip is currently within budget!")

    elif expenses["remaining_budget"] == 0:
        print("\nYou have used your entire travel budget!")

    else:
        print("\nWARNING: Your trip is over budget!")

        print(
            f"You are ${abs(expenses['remaining_budget']):.2f} "
            "over your budget."
        )

