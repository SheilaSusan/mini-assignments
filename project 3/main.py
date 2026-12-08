from moto import Moto
from fleet_manager import load_fleet, add_vehicle, remove_vehicle, rent_vehicle


def display_report(fleet):
    """Displays the rental count, revenue, helmets, and carbon footprint for every vehicle."""
    print("\n--- Omondi's Vehicle Rental Report ---")
    if not fleet:
        print("No vehicles currently in the fleet.")
        return

    total_co2 = 0
    for plate_number, vehicle in fleet.items():
        co2 = vehicle.carbon_footprint()
        total_co2 += co2
        helmet_info = f", Helmets: {vehicle.no_of_helmets}" if isinstance(vehicle, Moto) else ""
        v_type = "Moto" if isinstance(vehicle, Moto) else "Car"

        print(
            f"[{v_type}] Plate: {plate_number}, Model: {vehicle.model}, "
            f"Release Year: {vehicle.release_year}, Acquired Year: {vehicle.acquired_year}{helmet_info}, "
            f"Times Rented: {vehicle.times_rented}, Money Made: ${vehicle.money_made:.2f} | "
            f"CO2: {co2:,}g"
        )

    print(f"\nTotal CO2 Emissions for Fleet: {total_co2:,}g")


def main():
    """Runs an interactive menu loop for managing Omondi's vehicle rental business."""
    fleet = load_fleet()

    while True:
        print("\n===============================")
        print("  OMONDI'S VEHICLE RENTAL SYSTEM")
        print("===============================")
        print("1. Rent a vehicle")
        print("2. Add a new vehicle")
        print("3. Remove a vehicle")
        print("4. View fleet report (rentals & money made)")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            plate_number = input("Enter vehicle plate number to rent: ").strip().upper()
            try:
                rental_fee = float(input("Enter rental fee ($): "))
                if rental_fee < 0:
                    print("Rental fee cannot be negative.")
                    continue
                rent_vehicle(fleet, plate_number, rental_fee)
            except ValueError:
                print("Invalid amount. Please enter a numeric rental fee.")

        elif choice == "2":
            vehicle_type = input("Enter vehicle type (Car or Moto): ").strip().capitalize()
            if vehicle_type not in ("Car", "Moto"):
                print("Invalid vehicle type. Please enter Car or Moto.")
                continue

            plate_number = input(f"Enter new {vehicle_type.lower()} plate number: ").strip().upper()
            model = input(f"Enter {vehicle_type.lower()} model: ").strip()

            try:
                release_year = int(input("Enter release year: "))
                acquired_year = int(input("Enter year acquired: "))
                add_vehicle(fleet, vehicle_type, model, release_year, acquired_year, plate_number)
            except ValueError:
                print("Invalid input. Please enter whole numbers for years and helmets.")

        elif choice == "3":
            plate_number = input("Enter vehicle plate number to remove: ").strip().upper()
            remove_vehicle(fleet, plate_number)

        elif choice == "4":
            display_report(fleet)

        elif choice == "5":
            print("Exiting Omondi's Rental System. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()