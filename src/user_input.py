"""Member 1: Handles user inputs and basic input validation."""

VALID_CLASSES = ("General", "Sleeper", "3AC", "2AC", "1AC")


def get_passenger_details(available_routes):
    """Prompt user for booking details and return them as a dictionary."""
    print("\n--- AVAILABLE ROUTES ---")
    shown = set()
    for (src, dest), dist in available_routes.items():
        if (dest, src) not in shown:
            print(f"  {src} <-> {dest} ({dist} km)")
            shown.add((src, dest))

    source = input("\nEnter Source Station: ").strip().title()
    destination = input("Enter Destination Station: ").strip().title()

    if (source, destination) not in available_routes:
        raise ValueError("Invalid route. Please choose from the listed stations.")

    print(f"Available Classes: {', '.join(VALID_CLASSES)}")
    raw_class = input("Enter Travel Class: ").strip()
    class_map = {c.lower(): c for c in VALID_CLASSES}
    if raw_class.lower() not in class_map:
        raise ValueError(f"Invalid class. Choose from {VALID_CLASSES}.")
    travel_class = class_map[raw_class.lower()]

    name = input("Enter Passenger Name: ").strip().title()
    if not name:
        raise ValueError("Passenger name cannot be empty.")

    age = int(input("Enter Passenger Age: ").strip())
    if age < 0 or age > 120:
        raise ValueError("Age must be between 0 and 120.")

    return {
        "passenger_name": name,
        "age": age,
        "source": source,
        "destination": destination,
        "travel_class": travel_class,
    }
