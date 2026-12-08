from vehicle import Vehicle

class Car(Vehicle):
    def carbon_footprint(self):
        return self.years_since_released() * 12000 * 15 * 9

    def to_dict(self):
        data = super().to_dict()
        data["type"] = "Car"
        return data