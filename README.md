# RailRush - Train Ticket Fare Calculator

A modular Python CLI application for calculating train ticket fares, applying age-based concessions, generating PNR numbers, and saving e-ticket summaries.

## Team Members
- Member 1: Ritu S Gupta (user_input.py, fare_calc.py, discount_pnr.py, routes.csv, unit tests)
- Member 2: Ashwini K (main.py, ticket formatting & storage)

## How to Run
python3 -m src.main

## Run Tests & Linter
python3 -m unittest discover -s tests
pylint src/ tests/
