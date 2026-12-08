from vehicle import Vehicle

class Moto(Vehicle):
    def __init__(self, plate_number: str, model: str, release_year: int, acquired_year: int, no_of_helmets: int, money_made: float = 0.0, times_rented: int = 0):
        super().__init__(plate_number, model, release_year, acquired_year, money_made, times_rented)
        self.no_of_helmets = no_of_helmets

    def carbon_footprint(self):
        return self.years_since_released() * 10000 * 2 * 9

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "Moto"
        data ["no_of_helmets"] = self.no_of_helmets
        return data