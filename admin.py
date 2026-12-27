import csv


# Admin Login
def admin_login():
    username = input("Enter Admin Username: ")
    password = input("Enter Admin Password: ")

    with open("data/admin.csv", "r") as f:
        a = csv.reader(f)
        next(a)

        for i in a:
            if i[1] == username:
                if i[2] == password:
                    print("Admin Login Successful")
                    admin_menu()
                else:
                    print("Incorrect Password")
                return

    print("Admin Not Found")


# View All Passengers
def view_all_passengers():
    with open("data/passengers.csv", "r") as f:
        a = csv.reader(f)
        next(a)

        found = False

        for i in a:
            found = True
            print("----------------------")
            print("Passenger ID:", i[0])
            print("Name:", i[1])
            print("Phone:", i[2])

        if not found:
            print("No passengers registered")


# View All Captains
def view_all_captains():
    with open("data/captains.csv", "r") as f:
        a = csv.reader(f)
        next(a)

        found = False

        for i in a:
            found = True
            print("----------------------")
            print("Captain ID:", i[0])
            print("Name:", i[1])
            print("Phone:", i[2])
            print("Availability:", i[4])

        if not found:
            print("No captains registered")


# View All Rides
def view_all_rides():
    with open("data/rides.csv", "r") as f:
        a = csv.reader(f)
        next(a)

        found = False

        for i in a:
            found = True
            print("----------------------")
            print("Ride ID:", i[0])
            print("Passenger ID:", i[1])
            print("Captain ID:", i[2])
            print("Pickup:", i[3])
            print("Destination:", i[4])
            print("Distance:", i[5], "KM")
            print("Fare: Rs.", i[6])
            print("Status:", i[7])

        if not found:
            print("No rides found")


# Search Ride
def search_ride():
    ride_id = input("Enter Ride ID: ")

    with open("data/rides.csv", "r") as f:
        a = csv.reader(f)
        next(a)

        for i in a:
            if i[0] == ride_id:
                print("----------------------")
                print("Ride ID:", i[0])
                print("Passenger ID:", i[1])
                print("Captain ID:", i[2])
                print("Pickup:", i[3])
                print("Destination:", i[4])
                print("Distance:", i[5], "KM")
                print("Fare: Rs.", i[6])
                print("Status:", i[7])
                return

    print("Ride not found")


# Ride Reports
def ride_reports():
    total_rides = 0
    completed = 0
    cancelled = 0
    pending = 0
    rejected = 0
    earnings = 0

    with open("data/rides.csv", "r") as f:
        a = csv.reader(f)
        next(a)

        for i in a:
            total_rides += 1

            if i[7] == "Completed":
                completed += 1
                earnings += float(i[6])

            elif i[7] == "Cancelled":
                cancelled += 1

            elif i[7] == "Pending":
                pending += 1

            elif i[7] == "Rejected":
                rejected += 1

    print("\n---------- RIDEX REPORTS ----------")
    print("Total Rides:", total_rides)
    print("Completed Rides:", completed)
    print("Cancelled Rides:", cancelled)
    print("Pending Rides:", pending)
    print("Rejected Rides:", rejected)
    print("Total Completed Ride Fare: Rs.", earnings)


# View Payment Records
def view_payments():
    with open("data/payments.csv", "r") as f:
        a = csv.reader(f)
        next(a)

        found = False

        for i in a:
            found = True
            print("----------------------")
            print("Payment ID:", i[0])
            print("Ride ID:", i[1])
            print("Amount: Rs.", i[2])
            print("Payment Status:", i[3])

        if not found:
            print("No payment records found")


# Admin Menu
def admin_menu():
    while True:
        print("\n---------- RIDEX ADMIN MENU ----------")
        print("1. View All Passengers")
        print("2. View All Captains")
        print("3. View All Rides")
        print("4. Search Ride")
        print("5. Ride Reports")
        print("6. View Payments")
        print("7. Logout")

        choice = input("Enter your option: ")

        if choice == "1":
            view_all_passengers()

        elif choice == "2":
            view_all_captains()

        elif choice == "3":
            view_all_rides()

        elif choice == "4":
            search_ride()

        elif choice == "5":
            ride_reports()

        elif choice == "6":
            view_payments()

        elif choice == "7":
            print("Admin Logout Successful")
            break

        else:
            print("Invalid option")
