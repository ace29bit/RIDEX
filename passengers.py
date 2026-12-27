from fare import calc_fare
from rides import assign_captain
import csv
class Passenger:
    def __init__(self,passenger_id,name,phone,password):
        self.passenger_id=passenger_id
        self.name=name
        self.phone=phone
        self.password=password
    def display_details(self):
        print(self.passenger_id,self.name,self.phone)
def view_passengers():
    with open("data/passengers.csv","r") as p:
        a=csv.reader(p)
        next(a)
        for i in a:
            print(f"{i[0]}-{i[1]}")

def register_passenger():
    last_id = None

    with open("data/passengers.csv", "r") as p:
        a = csv.reader(p)
        next(a)

        for i in a:
            last_id = i[0]

    if last_id is None:
        new_id = "P101"
    else:
        number = int(last_id[1:])
        new_id = "P" + str(number + 1)

    print("New Passenger ID:", new_id)
    name=input("Enter your name: ")
    while True:
        phone=input("Enter your mobile number: ")
        if len(phone)==10 and phone.isdigit():
            with open("data/passengers.csv","r") as p:
                a=csv.reader(p)
                exist=False
                next(a)
                for i in a:
                    if i[2]==phone:
                        exist=True
                        break
                if exist:
                    print("Mobile number is already registered")
                else:
                    print("Number is available")
                    break
        else:
            print("Invalid number, Enter 10 numbers")
    password=input("Create password: ")
    passenger = Passenger(new_id, name, phone, password)
    with open("data/passengers.csv", "a", newline="") as p:
        a = csv.writer(p)
        a.writerow([passenger.passenger_id,
                    passenger.name,
                    passenger.phone,
                    passenger.password])
    passenger.display_details()
#register_passenger()
#login
def passenger_login():
    user=input("Enter Passenger ID or Mobile Number: ")
    password=input("Enter the Password: ")
    with open("data/passengers.csv","r") as p:
        a=csv.reader(p)
        next(a)
        found=False
        for i in a:
            if i[0]==user or i[2]==user:
                found=True
                if password==i[3]:
                    print("Login successfull")
                    passengers_menu(i[0])
                else:
                    print("Incorrect password")
                break
        if not found:
            print("Passenger Not found")
def book_ride(user):
    pickup=input("Enter your pickup location: ")
    drop=input("Enter your drop location: ")
    while True:
        try:
            distance=int(input("Enter the estimated distance(KM): "))
        except ValueError:
            print("Provide a valid distance")
        else:
            if distance>0:
                break
            else:
                print("Distance must be greater than Zero")
    fare=calc_fare(distance)
    print("Estimated amount: ",fare)
    while True:
        choice=input("Confirm your RIDE(yes/no): ").lower()
        if choice=="yes":
            new_id=ride_id()
            save_ride(new_id, user, pickup, drop, distance, fare)
            assign_captain(new_id)
            print("Ride confirmed")
            print("Your RIDE is: ",new_id)
            break
        elif choice=="no":
            print("Ride Cancelled")
            break
        else:
            print("Kindly select your options")
def passengers_menu(user):
    while True:
        print("\n----------RIDEX PASSENGERS MENU------------")
        print("1.View Profile")
        print("2.Book Ride")
        print("3.Cancel Ride")
        print("4.Ride History")
        print("5.Logout")

        choice=input("Enter your option: ")
        if choice=="1":
            with open("data/passengers.csv","r") as p:
                a=csv.reader(p)
                next(a)
                for i in a:
                    if user==i[0]:
                        print(i[0])
                        print(i[1])
                        print(i[2])
        elif choice=="5":
            print("Logout successfully")
            break
        elif choice=="2":
            book_ride(user)
        elif choice=="3":
            cancel_ride(user)
        elif choice=="4":
            with open("data/rides.csv","r") as r:
                a=csv.reader(r)
                next(a)
                found=False
                for i in a:
                    if user==i[1]:
                        found=True
                        print("Ride ID",i[0])
                        print("PickUP",i[3])
                        print("Destination",i[4])
                        print("Distance",i[5])
                        print("Fare",i[6])
                        print("Ride Status",i[7])
                if not found:
                    print("No ride History found")
def ride_id():
    last=None
    with open("data/rides.csv","r") as r:
        a=csv.reader(r)
        next(a)
        for i in a:
            last=i[0]
    if last is None:
        new="R101"
    else:
        number=int(last[1:])
        new="R"+str(number+1)
    return new
def save_ride(ride_id, user, pickup, drop, distance, fare):
    with open("data/rides.csv", "a", newline="") as r:
        a = csv.writer(r)
        a.writerow([ride_id, user, "Pending", pickup, drop, distance, fare, "Pending"])
#cancel ride

def cancel_ride(user):
    ride = input("Enter Ride ID: ")

    rows = []
    cancelled = False
    found = False

    with open("data/rides.csv", "r") as r:
        a = csv.reader(r)
        header = next(a)

        for i in a:
            if i[0] == ride and i[1] == user:
                found = True

                if i[7] == "Pending":
                    i[7] = "Cancelled"
                    cancelled = True
                    print("Ride cancelled successfully")
                else:
                    print("This ride cannot be cancelled")

            rows.append(i)

    if not found:
        print("Ride not found")

    elif cancelled:
        with open("data/rides.csv", "w", newline="") as r:
            a = csv.writer(r)
            a.writerow(header)
            a.writerows(rows)


            


















