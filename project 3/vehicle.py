from datetime import date

class Vehicle:
    def __init__(self, plate_number: str, model: str, release_year: int, acquired_year: int, money_made: float = 0.0, times_rented: int = 0):
        self.plate_number = plate_number
        self.model = model
        self.release_year = release_year
        self.acquired_year = acquired_year
        self.money_made = money_made
        self.times_rented = times_rented

    def years_since_released(self):
        return max(0, date.today().year - self.release_year)

    def rent(self, rental_fee: float):
        self.times_rented += 1
        self.money_made += rental_fee

    def to_dict(self):
        return {
            "model": self.model,
            "release_year": self.release_year,
            "acquired_year": self.acquired_year,
            "money_made": self.money_made,
            "times_rented": self.times_rented,
        }