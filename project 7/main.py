from cs_student import CS_student
from bs_student import BS_student

def main():
    # Create a CS student
    cs_student = CS_student(
        name="Alice", 
        grade="A", 
        year=2, 
        email="alice@example.com", 
        github_account="alice_github"
    )

    # Create a BS student
    bs_student = BS_student(
        name="Bob", 
        grade="B", 
        year=3, 
        email="bob@example.com",
        venture="EcoTech"
    )

    print("CS Student Details:")
    cs_student.learn()
    cs_student.push_code("project-repo")


    print("\nBS Student Details:")
    bs_student.learn()
    bs_student.pitch_idea()

if __name__ == "__main__":
        main()