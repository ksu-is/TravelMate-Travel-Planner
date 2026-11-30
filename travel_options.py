# TravelMate - Travel Options
# Sample travel information for 20 popular U.S. destinations.
# Prices and lodging/restaurant names are fictional examples.

# Each city includes its state and three real attractions.
city_data = {
    "New York City": {
        "state": "New York",
        "attractions": [
            ("Statue of Liberty", 30),
            ("Empire State Building", 45),
            ("Central Park", 0)
        ]
    },
    "Las Vegas": {
        "state": "Nevada",
        "attractions": [
            ("Bellagio Fountains", 0),
            ("High Roller Observation Wheel", 30),
            ("Fremont Street Experience", 0)
        ]
    },
    "Los Angeles": {
        "state": "California",
        "attractions": [
            ("Universal Studios Hollywood", 110),
            ("Hollywood Walk of Fame", 0),
            ("Griffith Observatory", 0)
        ]
    },
    "Orlando": {
        "state": "Florida",
        "attractions": [
            ("Walt Disney World", 150),
            ("Universal Orlando Resort", 120),
            ("SeaWorld Orlando", 100)
        ]
    },
    "Chicago": {
        "state": "Illinois",
        "attractions": [
            ("Millennium Park", 0),
            ("Shedd Aquarium", 45),
            ("Willis Tower Skydeck", 35)
        ]
    },
    "Washington, D.C.": {
        "state": "District of Columbia",
        "attractions": [
            ("Lincoln Memorial", 0),
            ("Smithsonian National Air and Space Museum", 0),
            ("Washington Monument", 25)
        ]
    },
    "Miami": {
        "state": "Florida",
        "attractions": [
            ("South Beach", 0),
            ("Vizcaya Museum and Gardens", 25),
            ("Miami Seaquarium", 50)
        ]
    },
    "San Francisco": {
        "state": "California",
        "attractions": [
            ("Golden Gate Bridge", 0),
            ("Alcatraz Island Tour", 45),
            ("Pier 39", 0)
        ]
    },
    "Boston": {
        "state": "Massachusetts",
        "attractions": [
            ("Freedom Trail", 0),
            ("New England Aquarium", 35),
            ("Museum of Fine Arts", 27)
        ]
    },
    "Seattle": {
        "state": "Washington",
        "attractions": [
            ("Space Needle", 40),
            ("Pike Place Market", 0),
            ("Chihuly Garden and Glass", 35)
        ]
    },
    "Atlanta": {
        "state": "Georgia",
        "attractions": [
            ("Georgia Aquarium", 45),
            ("World of Coca-Cola", 25),
            ("Atlanta Botanical Garden", 30)
        ]
    },
    "San Diego": {
        "state": "California",
        "attractions": [
            ("San Diego Zoo", 75),
            ("Balboa Park", 0),
            ("USS Midway Museum", 35)
        ]
    },
    "Nashville": {
        "state": "Tennessee",
        "attractions": [
            ("Country Music Hall of Fame", 30),
            ("Grand Ole Opry", 55),
            ("Ryman Auditorium", 35)
        ]
    },
    "New Orleans": {
        "state": "Louisiana",
        "attractions": [
            ("French Quarter", 0),
            ("National WWII Museum", 35),
            ("Audubon Zoo", 25)
        ]
    },
    "Denver": {
        "state": "Colorado",
        "attractions": [
            ("Denver Botanic Gardens", 20),
            ("Denver Museum of Nature and Science", 25),
            ("Red Rocks Park and Amphitheatre", 0)
        ]
    },
    "Phoenix": {
        "state": "Arizona",
        "attractions": [
            ("Desert Botanical Garden", 30),
            ("Heard Museum", 25),
            ("Camelback Mountain", 0)
        ]
    },
    "Dallas": {
        "state": "Texas",
        "attractions": [
            ("Dallas World Aquarium", 30),
            ("Perot Museum of Nature and Science", 25),
            ("Dallas Arboretum", 20)
        ]
    },
    "Houston": {
        "state": "Texas",
        "attractions": [
            ("Space Center Houston", 35),
            ("Houston Museum of Natural Science", 25),
            ("Houston Zoo", 25)
        ]
    },
    "Philadelphia": {
        "state": "Pennsylvania",
        "attractions": [
            ("Liberty Bell", 0),
            ("Independence Hall", 0),
            ("Philadelphia Museum of Art", 30)
        ]
    },
    "Honolulu": {
        "state": "Hawaii",
        "attractions": [
            ("Pearl Harbor National Memorial", 0),
            ("Diamond Head State Monument", 5),
            ("Waikiki Beach", 0)
        ]
    }
}


# Create sample travel options for every city.
# Hotel and pet hotel prices are per night.
# Restaurant and attraction prices are per person.

hotels = []
restaurants = []
attractions = []
pet_hotels = []

for city, information in city_data.items():

    # Hotel options
    hotel_options = [
        ("Comfort Stay Hotel", 110),
        ("City Center Suites", 150),
        ("Grand Destination Resort", 210)
    ]

    for name, price in hotel_options:
        hotels.append({
            "name": city + " " + name,
            "destination": city,
            "state": information["state"],
            "description": "A sample hotel option for travelers.",
            "price": price
        })

    # Restaurant options
    restaurant_options = [
        ("Local Favorites Cafe", 18),
        ("Downtown Family Grill", 28),
        ("Signature Dining House", 42)
    ]

    for name, price in restaurant_options:
        restaurants.append({
            "name": city + " " + name,
            "destination": city,
            "state": information["state"],
            "description": "A sample restaurant offering meals for travelers.",
            "price": price
        })

    # Attraction options
    for name, price in information["attractions"]:
        attractions.append({
            "name": name,
            "destination": city,
            "state": information["state"],
            "description": "A popular attraction to explore during your trip.",
            "price": price
        })

    # Pet hotel options
    pet_hotel_options = [
        ("Happy Tails Pet Boarding", 35),
        ("Paws and Play Pet Resort", 50),
        ("Luxury Pet Lodge", 70)
    ]

    for name, price in pet_hotel_options:
        pet_hotels.append({
            "name": city + " " + name,
            "destination": city,
            "state": information["state"],
            "description": "A sample overnight boarding option for pets.",
            "price": price
        })


# Display available travel options based on destination.

def display_options(category, destination):
    """Display numbered travel options for a destination."""

    available_categories = {
        "hotels": hotels,
        "restaurants": restaurants,
        "attractions": attractions,
        "pet_hotels": pet_hotels
    }

    if category not in available_categories:
        print("\nInvalid category.")
        return []

    matching_options = [
        option
        for option in available_categories[category]
        if option["destination"].lower() == destination.lower()
    ]

    category_names = {
        "hotels": "HOTELS",
        "restaurants": "RESTAURANTS",
        "attractions": "ATTRACTIONS",
        "pet_hotels": "PET HOTELS"
    }

    price_descriptions = {
        "hotels": "per night",
        "restaurants": "per person",
        "attractions": "per person",
        "pet_hotels": "per pet, per night"
    }

    print(f"\n========== AVAILABLE {category_names[category]} ==========")

    if not matching_options:
        print("No options available for this destination.")
        return []

    for number, option in enumerate(matching_options, start=1):
        print(f"\n{number}. {option['name']}")
        print(f"   {option['description']}")
        print(
            f"   Price: ${option['price']:.2f} "
            f"{price_descriptions[category]}"
        )

    print(f"\n{len(matching_options) + 1}. Return to Previous Menu")

    return matching_options


def display_destinations():
    """Display all available travel destinations."""

    print("\n========== AVAILABLE DESTINATIONS ==========")

    for number, (city, information) in enumerate(city_data.items(), start=1):
        print(f"{number}. {city}, {information['state']}")


def get_destinations():
    """Return a list of available destination names."""

    return list(city_data.keys())

