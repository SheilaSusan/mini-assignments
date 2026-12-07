class Student:
    def __init__(self, name: str, grade: str, year: int, email: str):
        self.name = name
        self.grade = grade
        self.year = year
        self.email = email


    def learn(self):
        print(f"{self.name} is learning.")