
from database import get_students


def main():

    students = get_students()

    for student in students:
        print(
            f"ID: {student[0]} | "
            f"Name: {student[1]} | "
            f"Email: {student[2]}"
        )


if __name__ == "__main__":
    main()
