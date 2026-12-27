import csv


class Captain:
    def __init__(self, captain_id, name, phone, password, availability):
        self.captain_id = captain_id
        self.name = name
        self.phone = phone
        self.password = password
        self.availability = availability

    def display_details(self):
        print("Captain ID:", self.captain_id)
        print("Name:", self.name)
        print("Phone:", self.phone)
        print("Availability:", self.availability)


# Generate Captain ID
def captain_id():
    last = None
    with open("data/captains.csv", "r") as f:
        a = csv.reader(f)
        next(a)
        for i in a:
            last = i[0]
    if last is None:
        return "C101"
    number = int(last[1:])
    return "C" + str(number + 1)

# Captain Registration
def register_captain():
    new_id = captain_id()
    print("New Captain ID:", new_id)

    name = input("Enter your name: ")

    while True:
        phone = input("Enter your mobile number: ")
        if len(phone) != 10 or not phone.isdigit():
            print("Enter a valid 10-digit number")
            continue
        with open("data/captains.csv", "r") as f:
            a = csv.reader(f)
            next(a)

            exists = False

            for i in a:
                if i[2] == phone:
                    exists = True
                    break

        if exists:
            print("Mobile number already registered")
        else:
            break

    password = input("Create password: ")

    captain = Captain(new_id, name, phone, password, "Offline")

    with open("data/captains.csv", "a", newline="") as f:
        a = csv.writer(f)
        a.writerow([
            captain.captain_id,
            captain.name,
            captain.phone,
            captain.password,
            captain.availability
        ])

    print("Captain registered successfully")
    captain.display_details()


# Captain Login
def captain_login():
    user = input("Enter Captain ID or Mobile Number: ")
    password = input("Enter password: ")

    with open("data/captains.csv", "r") as f:
        a = csv.reader(f)
        next(a)

        for i in a:
            if i[0] == user or i[2] == user:
                if i[3] == password:
                    print("Login successful")
                    captain_menu(i[0])
                else:
                    print("Incorrect password")
                return

    print("Captain not found")


# Change Availability
def change_availability(user):
    rows = []

    with open("data/captains.csv", "r") as f:
        a = csv.reader(f)
        header = next(a)

        for i in a:
            if i[0] == user:
                if i[4] == "Online":
                    i[4] = "Offline"
                else:
                    i[4] = "Online"

                print("Availability:", i[4])

            rows.append(i)

    with open("data/captains.csv", "w", newline="") as f:
        a = csv.writer(f)
        a.writerow(header)
        a.writerows(rows)


# View Captain Profile
def view_captain(user):
    with open("data/captains.csv", "r") as f:
        a = csv.reader(f)
        next(a)

        for i in a:
            if i[0] == user:
                print("Captain ID:", i[0])
                print("Name:", i[1])
                print("Phone:", i[2])
                print("Availability:", i[4])
                break


# View Pending Ride Requests
def view_requests(user):
    found = False

    with open("data/rides.csv", "r") as f:
        a = csv.reader(f)
        next(a)

        for i in a:
            if i[2] == user and i[7] == "Pending":
                found = True

                print("----------------------")
                print("Ride ID:", i[0])
                print("Passenger ID:", i[1])
                print("Pickup:", i[3])
                print("Destination:", i[4])
                print("Distance:", i[5], "KM")
                print("Fare: Rs.", i[6])

    if not found:
        print("No pending ride requests")


# Accept or Reject Ride
def respond_ride(user):
    ride = input("Enter Ride ID: ")
    choice = input("Accept or Reject? ").lower()

    if choice not in ("accept", "reject"):
        print("Invalid choice")
        return

    rows = []
    updated = False

    with open("data/rides.csv", "r") as f:
        a = csv.reader(f)
        header = next(a)

        for i in a:
            if i[0] == ride and i[2] == user and i[7] == "Pending":
                updated = True

                if choice == "accept":
                    i[2] = user
                    i[7] = "Accepted"
                    print("Ride accepted successfully")
                else:
                    i[7] = "Rejected"
                    print("Ride rejected")

            rows.append(i)

    if not updated:
        print("Ride request not available")

    elif choice == "accept":
        with open("data/rides.csv", "w", newline="") as f:
            a = csv.writer(f)
            a.writerow(header)
            a.writerows(rows)

    elif choice == "reject":
        with open("data/rides.csv", "w", newline="") as f:
            a = csv.writer(f)
            a.writerow(header)
            a.writerows(rows)


# Start Ride
def start_ride(user):
    ride = input("Enter Ride ID: ")

    rows = []
    updated = False

    with open("data/rides.csv", "r") as f:
        a = csv.reader(f)
        header = next(a)

        for i in a:
            if i[0] == ride and i[2] == user and i[7] == "Accepted":
                i[7] = "In Progress"
                updated = True
                print("Ride started successfully")

            rows.append(i)

    if not updated:
        print("Ride cannot be started")

    else:
        with open("data/rides.csv", "w", newline="") as f:
            a = csv.writer(f)
            a.writerow(header)
            a.writerows(rows)


# Complete Ride
def complete_ride(user):
    ride = input("Enter Ride ID: ")

    rows = []
    updated = False
    amount = 0

    with open("data/rides.csv", "r") as f:
        a = csv.reader(f)
        header = next(a)

        for i in a:
            if i[0] == ride and i[2] == user and i[7] == "In Progress":
                i[7] = "Completed"
                amount = float(i[6])
                updated = True
                print("Ride completed successfully")
                print("Your earnings: Rs.", amount)

            rows.append(i)

    if not updated:
        print("Ride cannot be completed")

    else:
        with open("data/rides.csv", "w", newline="") as f:
            a = csv.writer(f)
            a.writerow(header)
            a.writerows(rows)

        with open("data/payments.csv", "a", newline="") as f:
            a = csv.writer(f)
            a.writerow([
                "PAY" + ride[1:],
                ride,
                amount,
                "Pending"
            ])


# Captain Ride History and Earnings
def captain_history(user):
    found = False
    earnings = 0

    with open("data/rides.csv", "r") as f:
        a = csv.reader(f)
        next(a)

        for i in a:
            if i[2] == user:
                found = True

                print("----------------------")
                print("Ride ID:", i[0])
                print("Pickup:", i[3])
                print("Destination:", i[4])
                print("Fare:", i[6])
                print("Status:", i[7])

                if i[7] == "Completed":
                    earnings += float(i[6])

    if not found:
        print("No ride history found")

    print("Total earnings: Rs.", earnings)


# Captain Menu
def captain_menu(user):
    while True:
        print("\n---------- RIDEX CAPTAIN MENU ----------")
        print("1. View Profile")
        print("2. Online / Offline")
        print("3. View Ride Requests")
        print("4. Accept / Reject Ride")
        print("5. Start Ride")
        print("6. Complete Ride")
        print("7. Ride History and Earnings")
        print("8. Logout")

        choice = input("Enter your option: ")

        if choice == "1":
            view_captain(user)

        elif choice == "2":
            change_availability(user)

        elif choice == "3":
            view_requests(user)

        elif choice == "4":
            respond_ride(user)

        elif choice == "5":
            start_ride(user)

        elif choice == "6":
            complete_ride(user)

        elif choice == "7":
            captain_history(user)

        elif choice == "8":
            print("Logout successful")
            break

        else:
            print("Invalid option")
