"""Travel Planner System."""

DESTINATIONS = {
    "D01": {"name": "Muscat", "cost": 25, "region": "Muscat"},
    "D02": {"name": "Nizwa", "cost": 20, "region": "Al Dakhiliyah"},
    "D03": {"name": "Salalah", "cost": 40, "region": "Dhofar"},
    "D04": {"name": "Sur", "cost": 30, "region": "Al Sharqiyah"}
}


def search_destinations(query):
    """Search for available destinations."""
    query = query.strip().lower()
    results = []

    for code, data in DESTINATIONS.items():
        if (query in data["name"].lower()
                or query in data["region"].lower()
                or query in code.lower()):
            results.append(code)

    return results


def calculate_cost(cost, days):
    """Calculate the estimated travel cost."""
    return cost * days


def add_trip(itinerary, code, days):
    """Add a destination to the itinerary."""
    code = code.strip().upper()

    if code not in DESTINATIONS or days <= 0:
        return False

    itinerary.append({"code": code, "days": days})
    return True


def update_trip(itinerary, index, days):
    """Update the duration of a trip."""
    if 0 <= index < len(itinerary) and days > 0:
        itinerary[index]["days"] = days
        return True

    return False


def remove_trip(itinerary, index):
    """Remove a trip from the itinerary."""
    if 0 <= index < len(itinerary):
        itinerary.pop(index)
        return True

    return False


def trip_summary(itinerary):
    """Return total travel cost and duration."""
    total_cost = 0
    total_days = 0

    for trip in itinerary:
        cost = DESTINATIONS[trip["code"]]["cost"]
        total_cost += calculate_cost(cost, trip["days"])
        total_days += trip["days"]

    return total_cost, total_days


def display_destinations(codes):
    """Display available destinations."""
    if not codes:
        print("No destinations found.")

    for code in codes:
        data = DESTINATIONS[code]
        print(code, data["name"], data["cost"], "OMR/day")


def display_itinerary(itinerary):
    """Display planned trips."""
    if not itinerary:
        print("Your itinerary is empty.")
        return

    for index, trip in enumerate(itinerary, start=1):
        name = DESTINATIONS[trip["code"]]["name"]
        print(index, name, "-", trip["days"], "days")

    # Display the last three trips using slicing.
    recent = itinerary[-3:]

    recent_names = [
        DESTINATIONS[trip["code"]]["name"]
        for trip in recent
    ]

    # Use a set to identify unique destinations.
    unique = {
        DESTINATIONS[trip["code"]]["name"]
        for trip in itinerary
    }

    print("Recent trips:", ", ".join(recent_names))
    print("Unique destinations:", ", ".join(sorted(unique)))


def main():
    """Control the main program menu."""
    itinerary = []
    destination_codes = list(DESTINATIONS.keys())

    while True:
        print("\n--- Travel Planner System ---")
        print("1. View destinations")
        print("2. Search destinations")
        print("3. Add trip")
        print("4. View itinerary")
        print("5. Update trip")
        print("6. Remove trip")
        print("7. Trip summary")
        print("8. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                display_destinations(destination_codes)

            elif choice == "2":
                query = input("Enter destination: ")
                display_destinations(search_destinations(query))

            elif choice == "3":
                code = input("Enter destination ID: ")
                days = int(input("Enter number of days: "))

                if add_trip(itinerary, code, days):
                    print("Trip added successfully.")
                else:
                    print("Invalid destination or duration.")

            elif choice == "4":
                display_itinerary(itinerary)

            elif choice == "5":
                index = int(input("Enter trip number: ")) - 1
                days = int(input("Enter new duration: "))

                if update_trip(itinerary, index, days):
                    print("Trip updated successfully.")
                else:
                    print("Invalid trip or duration.")

            elif choice == "6":
                index = int(input("Enter trip number: ")) - 1

                if remove_trip(itinerary, index):
                    print("Trip removed successfully.")
                else:
                    print("Invalid trip number.")

            elif choice == "7":
                cost, duration = trip_summary(itinerary)
                print("Total cost:", cost, "OMR")
                print("Total duration:", duration, "days")

            elif choice == "8":
                print("Thank you for using Travel Planner!")
                break

            else:
                print("Invalid choice.")

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()
