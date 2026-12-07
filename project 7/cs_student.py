from student import Student

class CS_student(Student):
    def __init__(self, name: str, grade: str, year: int, email: str, github_account: str):
        super().__init__(name, grade, year, email)
        self.github_account = github_account


    def push_code(self, repo: str):
        print(f"{self.name} has pushed code to the {repo} repository on GitHub.")