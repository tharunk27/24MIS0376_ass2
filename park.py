# Smart Vehicle Parking System

parking_records = [
    {"vehicle_number": "CAR-101", "vehicle_type": "Car", "hours_parked": 4},
    {"vehicle_number": "BIKE-202", "vehicle_type": "Bike", "hours_parked": 6},
    {"vehicle_number": "CAR-303", "vehicle_type": "Car", "hours_parked": 8},
    {"vehicle_number": "BIKE-404", "vehicle_type": "Bike", "hours_parked": 3},
    {"vehicle_number": "CAR-505", "vehicle_type": "Car", "hours_parked": 2}
]

CAR_RATE = 5
BIKE_RATE = 2

# Calculate parking fee
for record in parking_records:
    if record["vehicle_type"].lower() == "car":
        record["parking_fee"] = record["hours_parked"] * CAR_RATE
    elif record["vehicle_type"].lower() == "bike":
        record["parking_fee"] = record["hours_parked"] * BIKE_RATE

# Display total revenue
total_revenue = sum(record["parking_fee"] for record in parking_records)
print("Total Revenue Generated: $", total_revenue)
print("-" * 40)

# Vehicle with highest parking fee
highest_fee_vehicle = max(parking_records, key=lambda x: x["parking_fee"])
print("Vehicle with the Highest Parking Fee:")
print("Number:", highest_fee_vehicle["vehicle_number"])
print("Fee: $", highest_fee_vehicle["parking_fee"])
print("-" * 40)

# Vehicles parked for more than 5 hours
print("Vehicles Parked for More Than 5 Hours:")
for record in parking_records:
    if record["hours_parked"] > 5:
        print(
            "Vehicle:",
            record["vehicle_number"],
            "| Type:",
            record["vehicle_type"],
            "| Hours:",
            record["hours_parked"]
        )

print("-" * 40)

# Sort by parking fee in descending order
sorted_records = sorted(
    parking_records,
    key=lambda x: x["parking_fee"],
    reverse=True
)

print("Sorted Records (By Parking Fee in Descending Order):")
for record in sorted_records:
    print(
        "Fee: $", record["parking_fee"],
        "| Number:", record["vehicle_number"],
        "| Type:", record["vehicle_type"],
        "| Hours:", record["hours_parked"]
    )
