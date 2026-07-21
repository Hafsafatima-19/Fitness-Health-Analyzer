from health import User
from utils import display_menu

users = []


def main():

    while True:
        display_menu()

        choice = input("Enter Choice: ")

        if choice == "1":

            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            height = float(input("Enter Height (meters): "))
            weight = float(input("Enter Weight (kg): "))

            user = User(name, age, height, weight)

            users.append(user)

            print("\nUser Added Successfully!")

        elif choice == "2":

            if len(users) == 0:
                print("\nNo users found.")

            else:
                print("\nUSER DETAILS")

                for user in users:
                    user.show_details()

        elif choice == "0":
            print("\nThank you for using Fitness & Health Analyzer.")
            break

        else:
            print("\nInvalid Choice. Try Again.")


if __name__ == "__main__":
    main()