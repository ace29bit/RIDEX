import csv
import os

from passengers import register_passenger, passenger_login
from captains import register_captain, captain_login
from admin import admin_login


# Initialize CSV files
def initialize_data():

    os.makedirs("data", exist_ok=True)

    files = [
        ("passengers.csv", ["passenger_id", "name", "phone", "password"]),
        ("captains.csv", ["captain_id", "name", "phone", "password", "availability"]),
        ("rides.csv", ["ride_id", "passenger_id", "captain_id", "pickup", "destination", "distance", "fare", "status"]),
        ("payments.csv", ["payment_id", "ride_id", "amount", "payment_status"]),
        ("admin.csv", ["admin_id", "username", "password"])
    ]

    for filename, header in files:
        path = os.path.join("data", filename)

        if not os.path.exists(path):
            with open(path, "w", newline="") as f:
                a = csv.writer(f)
                a.writerow(header)


# Main Menu
def main_menu():

    while True:

        print("\n========== WELCOME TO RIDEX ==========")
        print("1. Passenger")
        print("2. Captain")
        print("3. Admin")
        print("4. Exit")

        choice = input("Enter your option: ")

        if choice == "1":

            while True:
                print("\n---------- PASSENGER MENU ----------")
                print("1. Register")
                print("2. Login")
                print("3. Back")

                option = input("Enter your option: ")

                if option == "1":
                    register_passenger()

                elif option == "2":
                    passenger_login()

                elif option == "3":
                    break

                else:
                    print("Invalid option")

        elif choice == "2":

            while True:
                print("\n---------- CAPTAIN MENU ----------")
                print("1. Register")
                print("2. Login")
                print("3. Back")

                option = input("Enter your option: ")

                if option == "1":
                    register_captain()

                elif option == "2":
                    captain_login()

                elif option == "3":
                    break

                else:
                    print("Invalid option")

        elif choice == "3":
            admin_login()

        elif choice == "4":
            print("Thank you for choosing RIDEX!")
            break

        else:
            print("Invalid option. Try again.")


# Application Starting Point
if __name__ == "__main__":

    initialize_data()
    main_menu()
