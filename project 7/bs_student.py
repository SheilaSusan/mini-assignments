from student import Student

class BS_student(Student):
    def __init__(self, name: str, grade: str, year: int, email: str, venture: str):
        super().__init__(name, grade, year, email)
        self.venture = venture

    def pitch_idea(self):
        if self.venture:
            print(f"{self.name} is pitching their idea for {self.venture}.")
        else:
            print(f"{self.name} has no venture to pitch.")