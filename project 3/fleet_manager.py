import json
import os
from pyexpat import model
from car import Car
from moto import Moto

FILE_NAME = "fleet.json"

def load_fleet():
    if not os.path.exists(FILE_NAME):
        return {}

    with open(FILE_NAME, "r") as file:
        raw_data = json.load(file)

    fleet = {} 
    # creates an empty dictionary to hold the car fleet data. 
    for plate_number, details in raw_data.items():
        if details.get("type") == "Car":
            fleet[plate_number] = Car (
                plate_number = plate_number,
                model = details["model"],
                release_year = details["release_year"],
                acquired_year = details["acquired_year"],
                money_made = details["money_made"],
                times_rented = details["times_rented"],
            )
        else:
            fleet[plate_number] = Moto(
                plate_number = plate_number,
                model = details["model"],
                release_year = details["release_year"],
                acquired_year = details["acquired_year"],
                no_of_helmets = details.get("no_of_helmets", 0),
                money_made = details["money_made"],
                times_rented = details["times_rented"],
            )
    return fleet

def save_fleet(fleet):
    serialized = {plate: vehicle.to_dict() for plate, vehicle in fleet.items()}
    with open(FILE_NAME, "w") as file:
        json.dump(serialized, file, indent=4)

def add_vehicle(fleet, vehicle_type, model, release_year, acquired_year, plate_number):
    """Adds a new vehicle to Omondi's fleet if the plate number is not already registered."""
    if plate_number in fleet:
        print("Vehicle already available")
        return

    if vehicle_type == "Car":
        fleet[plate_number] = Car(
            plate_number,
            model,
            release_year,
            acquired_year
        )
    else:
        no_of_helmets = int(input("Enter number of helmets for the Moto: "))
        fleet[plate_number] = Moto(
            plate_number,
            model,
            release_year,
            acquired_year,
            no_of_helmets
        )

    save_fleet(fleet)
    print(f"{vehicle_type} added successfully")


def remove_vehicle(fleet, plate_number):
    """Removes a vehicle from the fleet using its plate number."""
    if plate_number in fleet:
        del fleet[plate_number]
        save_fleet(fleet)
        print("Removed successfully")
    else:
        print("Vehicle not found")


def rent_vehicle(fleet, plate_number, rental_fee):
    """Records a rental transaction by updating the vehicle's rental count and revenue."""
    if plate_number not in fleet:
        print("Vehicle not found in collection")
        return

    vehicle = fleet[plate_number]
    vehicle.rent(rental_fee)
    save_fleet(fleet)
    print("Vehicle rented successfully")

    if isinstance(vehicle, Moto):
        print(f"Helmets available for this moto: {vehicle.no_of_helmets}")