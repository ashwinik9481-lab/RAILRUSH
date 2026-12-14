import random
import string
from datetime import datetime

DISTANCES = {
    ("Bengaluru", "Chennai"): 350,
    ("Bengaluru", "Mumbai"): 980,
    ("Bengaluru", "Hyderabad"): 570,
    ("Chennai", "Mumbai"): 1330,
    ("Mumbai", "Delhi"): 1450,
}

CLASS_RATES = {
    "SL": 0.60,
    "3AC": 1.20,
    "2AC": 1.80,
    "1AC": 2.80,
}


def get_distance(source: str, destination: str) :
    src = source.strip().title()
    dst = destination.strip().title()
    if src == dst:
        return 0
    if (src, dst) in DISTANCES:
        return DISTANCES[(src, dst)]
    if (dst, src) in DISTANCES:
        return DISTANCES[(dst, src)]
    return None


def calculate_fare(distance_km: int, travel_class: str, age: int) -> dict:
    rate_per_km = CLASS_RATES[travel_class]
    base_fare = distance_km * rate_per_km

    discount_rate = 0.0
    passenger_category = "Adult"

    if age < 5:
        discount_rate = 1.00
        passenger_category = "Infant/Child (<5)"
    elif age <= 12:
        discount_rate = 0.50
        passenger_category = "Child (5-12)"
    elif age >= 60:
        discount_rate = 0.40
        passenger_category = "Senior Citizen (60+)"

    discount_amount = base_fare * discount_rate
    final_fare = base_fare - discount_amount

    return {
        "category": passenger_category,
        "base_fare": round(base_fare, 2),
        "discount_rate": int(discount_rate * 100),
        "discount_amount": round(discount_amount, 2),
        "final_fare": round(final_fare, 2),
    }


def generate_pnr(length: int = 10) -> str:
    chars = string.ascii_uppercase + string.digits
    return "".join(random.choices(chars, k=length))


def format_ticket_summary(pnr: str, source: str, destination: str, distance_km: int,
                          travel_class: str, age: int, fare_info: dict) -> str:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return (
        "========================================\n"
        "          RAILRUSH E-TICKET SUMMARY     \n"
        "========================================\n"
        f"PNR Number     : {pnr}\n"
        f"Booked At      : {timestamp}\n"
        f"Route          : {source.title()} -> {destination.title()} ({distance_km} km)\n"
        f"Travel Class   : {travel_class}\n"
        f"Passenger Age  : {age} ({fare_info['category']})\n"
        "----------------------------------------\n"
        f"Base Fare      : Rs. {fare_info['base_fare']:.2f}\n"
        f"Concession     : {fare_info['discount_rate']}% (-Rs. {fare_info['discount_amount']:.2f})\n"
        f"Total Fare     : Rs. {fare_info['final_fare']:.2f}\n"
        "========================================\n"
    )


def save_ticket_to_file(summary: str, filename: str = "railrush_tickets.txt") -> None:
    with open(filename, "a", encoding="utf-8") as file:
        file.write(summary + "\n")


def main() -> None:
    print("Welcome to RailRush Ticket Fare Calculator")
    print("Available cities: Bengaluru, Chennai, Mumbai, Hyderabad, Delhi")
    print("Classes: SL, 3AC, 2AC, 1AC\n")

    source = input("Enter Source Station: ").strip()
    destination = input("Enter Destination Station: ").strip()
    travel_class = input("Enter Travel Class (SL/3AC/2AC/1AC): ").strip().upper()

    if travel_class not in CLASS_RATES:
        print("Invalid travel class. Please choose from SL, 3AC, 2AC, or 1AC.")
        return

    distance_km = get_distance(source, destination)
    if distance_km is None:
        print("Route not found in rate table. Please check station names.")
        return
    if distance_km == 0:
        print("Source and destination cannot be the same.")
        return

    try:
        age = int(input("Enter Passenger Age: ").strip())
        if age < 0 or age > 120:
            print("Please enter a valid age between 0 and 120.")
            return
    except ValueError:
        print("Invalid age input. Please enter a whole number.")
        return

    fare_info = calculate_fare(distance_km, travel_class, age)
    pnr = generate_pnr()
    summary = format_ticket_summary(
        pnr, source, destination, distance_km, travel_class, age, fare_info
    )

    print("\n" + summary)
    save_ticket_to_file(summary)
    print("Ticket saved to 'railrush_tickets.txt'.")


if __name__ == "__main__":
    main()
