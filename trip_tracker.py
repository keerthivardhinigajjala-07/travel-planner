from dataclasses import dataclass, asdict
from datetime import datetime
import csv
import json
import pandas as pd

# File names
JSON_FILE = "trips.json"
CSV_FILE = "trips.csv"

# Lambda function
calculate_average = lambda total, count: total / count

# Dataclass
@dataclass
class Trip:
    trip_id: str
    destination: str
    places: dict
    travel_date: str
    total_budget: float
    average_expense: float
    status: str

# Function to accept valid expense
def get_expense(place):

    while True:
        try:
            expense = float(input(f"Enter expense for {place}: "))

            if expense < 0:
                print("Expense cannot be negative.")
            else:
                return expense

        except ValueError:
            print("Invalid input! Enter a number.")

# Function to validate date
def get_date():

    while True:
        travel_date = input("Enter Travel Date (DD-MM-YYYY): ")

        try:
            datetime.strptime(travel_date, "%d-%m-%Y")
            return travel_date

        except ValueError:
            print("Invalid date format!")

# Function to calculate trip status
def get_status(total):

    if total >= 50000:
        return "Luxury Trip"

    elif total >= 20000:
        return "Moderate Budget Trip"

    else:
        return "Budget Friendly Trip"

# Function to save trip records in JSON
def save_json(trips):

    try:
        trip_data = [asdict(trip) for trip in trips]

        with open(JSON_FILE, "w") as file:
            json.dump(trip_data, file, indent=4)

        print("Trip records saved in JSON successfully!")

    except OSError as error:
        print("Error saving JSON file:", error)

# Function to load trip records from JSON
def load_json():

    try:
        with open(JSON_FILE, "r") as file:
            trip_data = json.load(file)

        trips = []

        for record in trip_data:
            trip = Trip(**record)
            trips.append(trip)

        print("Trip records loaded successfully!")

        return trips

    except FileNotFoundError:
        print("No existing JSON file found. Starting new records.")
        return []

    except (json.JSONDecodeError, TypeError, KeyError) as error:
        print("Error reading JSON file:", error)
        return []

# Function to add trip
def add_trip(trips):

    print("\n--- ADD TRIP DETAILS ---")

    trip_id = input("Enter Trip ID: ").strip()

    if not trip_id:
        print("Trip ID cannot be empty.")
        return

    # Check duplicate ID
    for trip in trips:
        if trip.trip_id == trip_id:
            print("Trip ID already exists!")
            return

    destination = input("Enter Destination: ").strip()

    if not destination:
        print("Destination cannot be empty.")
        return

    while True:
        try:
            n = int(input("Enter number of places to visit: "))

            if n > 0:
                break

            print("Enter at least one place.")

        except ValueError:
            print("Enter a valid number.")

    places = {}

    for i in range(n):

        place = input(f"Enter Place {i + 1}: ").strip()

        while not place or place in places:
            print("Place name cannot be empty or duplicated.")
            place = input(f"Enter Place {i + 1}: ").strip()

        places[place] = get_expense(place)

    travel_date = get_date()

    total = sum(places.values())

    average = calculate_average(total, len(places))

    status = get_status(total)

    trip = Trip(
        trip_id,
        destination,
        places,
        travel_date,
        total,
        average,
        status
    )

    trips.append(trip)

    save_json(trips)

    print("\nTrip record added successfully!")

# Function to display one trip
def display_trip(trip):

    print("\nTrip ID:", trip.trip_id)
    print("Destination:", trip.destination)
    print("Travel Date:", trip.travel_date)

    print("\nPlace-wise Expenses:")

    for place, expense in trip.places.items():
        print(place, ":", expense)

    print("Total Budget:", trip.total_budget)
    print("Average Expense:", round(trip.average_expense, 2))
    print("Trip Status:", trip.status)

    print("-" * 50)

# Function to view all trips
def view_trips(trips):

    print("\n--- ALL TRIP RECORDS ---")

    if not trips:
        print("No trip records available.")
        return

    for trip in trips:
        display_trip(trip)

# Function to search trip
def search_trip(trips):

    trip_id = input("\nEnter Trip ID to search: ").strip()

    for trip in trips:

        if trip.trip_id == trip_id:
            print("\nTrip Found!")
            display_trip(trip)
            return

    print("Trip record not found.")

# Function to update trip expenses
def update_trip(trips):

    trip_id = input("\nEnter Trip ID to update: ").strip()

    for trip in trips:

        if trip.trip_id == trip_id:

            print("\nTrip Found!")

            for place in trip.places:
                trip.places[place] = get_expense(place)

            trip.total_budget = sum(trip.places.values())

            trip.average_expense = calculate_average(
                trip.total_budget,
                len(trip.places)
            )

            trip.status = get_status(trip.total_budget)

            trip.travel_date = get_date()

            save_json(trips)

            print("\nTrip record updated successfully!")
            return

    print("Trip record not found.")

# Function to delete trip
def delete_trip(trips):

    trip_id = input("\nEnter Trip ID to delete: ").strip()

    for trip in trips:

        if trip.trip_id == trip_id:

            trips.remove(trip)

            save_json(trips)

            print("Trip record deleted successfully!")
            return

    print("Trip record not found.")

# Function to display trip summary
def trip_summary(trips):

    if not trips:
        print("No trip records available.")
        return

    total_trips = len(trips)

    total_budget = sum(trip.total_budget for trip in trips)

    average_budget = total_budget / total_trips

    highest_trip = max(
        trips,
        key=lambda trip: trip.total_budget
    )

    print("\n--- TRIP SUMMARY ---")

    print("Total Trips:", total_trips)
    print("Total Budget:", total_budget)
    print("Average Budget:", round(average_budget, 2))

    print("\nHighest Budget Trip:")
    print("Destination:", highest_trip.destination)
    print("Budget:", highest_trip.total_budget)

# Function to display luxury trips
def luxury_trips(trips):

    result = [
        trip.destination
        for trip in trips
        if trip.status == "Luxury Trip"
    ]

    print("\n--- LUXURY TRIPS ---")

    if result:
        for destination in result:
            print(destination)

    else:
        print("No trips found.")

# Function to export trip records to CSV
def export_csv(trips):

    if not trips:
        print("No trip records available to export.")
        return

    try:
        with open(CSV_FILE, "w", newline="") as file:

            fieldnames = [
                "Trip_ID",
                "Destination",
                "Places",
                "Travel_Date",
                "Total_Budget",
                "Average_Expense",
                "Status"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()

            for trip in trips:

                record = {
                    "Trip_ID": trip.trip_id,
                    "Destination": trip.destination,
                    "Places": json.dumps(trip.places),
                    "Travel_Date": trip.travel_date,
                    "Total_Budget": trip.total_budget,
                    "Average_Expense": trip.average_expense,
                    "Status": trip.status
                }

                writer.writerow(record)

        print("Trip dataset exported to CSV successfully!")

    except OSError as error:
        print("Error exporting CSV file:", error)

# Function to read and display CSV using Pandas
def view_csv_dataset():

    try:
        df = pd.read_csv(CSV_FILE)

        print("\n--- TRIP DATASET FROM CSV ---")
        print(df)

        print("\nDataset Information:")
        print("Total Records:", len(df))
        print("Total Columns:", len(df.columns))

        print("\nColumn Names:")
        print(df.columns.tolist())

    except FileNotFoundError:
        print("CSV file not found. Export the dataset first.")

    except (pd.errors.EmptyDataError, pd.errors.ParserError) as error:
        print("Error reading CSV file:", error)

# Function to read and display JSON using Pandas
def view_json_dataset():

    try:
        df = pd.read_json(JSON_FILE)

        print("\n--- TRIP DATASET FROM JSON ---")
        print(df)

        print("\nDataset Information:")
        print("Total Records:", len(df))
        print("Total Columns:", len(df.columns))

        print("\nColumn Names:")
        print(df.columns.tolist())

    except FileNotFoundError:
        print("JSON file not found.")

    except (ValueError, TypeError) as error:
        print("Error reading JSON file:", error)

# Main function
def main():

    # Load previous trip records
    trips = load_json()

    while True:

        print("\n" + "=" * 55)
        print("              TRAVEL PLANNER")
        print("          Trip Budget Tracker")
        print("=" * 55)

        print("1. Add Trip Details")
        print("2. View All Trips")
        print("3. Search Trip by ID")
        print("4. Update Trip Expenses")
        print("5. Delete Trip Record")
        print("6. Display Trip Summary")
        print("7. Display Luxury Trips")
        print("8. Export Trip Dataset to CSV")
        print("9. View CSV Dataset using Pandas")
        print("10. View JSON Dataset using Pandas")
        print("11. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_trip(trips)

        elif choice == "2":
            view_trips(trips)

        elif choice == "3":
            search_trip(trips)

        elif choice == "4":
            update_trip(trips)

        elif choice == "5":
            delete_trip(trips)

        elif choice == "6":
            trip_summary(trips)

        elif choice == "7":
            luxury_trips(trips)

        elif choice == "8":
            export_csv(trips)

        elif choice == "9":
            view_csv_dataset()

        elif choice == "10":
            view_json_dataset()

        elif choice == "11":
            print("\nThank you for using TravelPlanner!")
            break

        else:
            print("Invalid choice! Please select 1 to 11.")

# Program execution
if __name__ == "__main__":
    main()
