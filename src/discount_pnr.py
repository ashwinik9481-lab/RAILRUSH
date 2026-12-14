"""Member 1: Handles age-based concessions and unique PNR generation."""

import random
import string


def apply_concession(base_fare, age):
    """Calculate discount and final fare based on passenger age."""
    if age < 0 or age > 120:
        raise ValueError("Age must be between 0 and 120.")

    if age <= 5:
        discount_percent = 100
    elif age <= 12:
        discount_percent = 50
    elif age >= 60:
        discount_percent = 40
    else:
        discount_percent = 0

    discount_amount = round(base_fare * (discount_percent / 100), 2)
    final_fare = round(base_fare - discount_amount, 2)

    return {
        "discount_percent": discount_percent,
        "discount_amount": discount_amount,
        "final_fare": final_fare,
    }


def generate_pnr():
    """Generate an 8-character unique PNR (e.g., RR482910)."""
    digits = "".join(random.choices(string.digits, k=6))
    return f"RR{digits}"
