import csv


# Find the first available captain
def find_available_captain():
    assigned_captains = []

    # Check captains who already have pending or active rides
    with open("data/rides.csv", "r") as r:
        a = csv.reader(r)
        next(a)

        for i in a:
            if i[2] != "Pending" and i[7] in ("Pending", "Accepted", "In Progress"):
                assigned_captains.append(i[2])

    # Find the first Online captain who has no active ride
    with open("data/captains.csv", "r") as c:
        a = csv.reader(c)
        next(a)

        for i in a:
            if i[4] == "Online" and i[0] not in assigned_captains:
                return i[0]

    return None


# Assign captain to a particular ride
def assign_captain(ride_id):
    rows = []
    header = []

    with open("data/rides.csv", "r") as r:
        a = csv.reader(r)
        header = next(a)

        for i in a:
            if i[0] == ride_id and i[2] == "Pending" and i[7] == "Pending":

                captain = find_available_captain()

                if captain is not None:
                    i[2] = captain
                    print("Captain assigned:", captain)
                    print("Waiting for captain acceptance")

                else:
                    print("No captains available")
                    print("Your ride is waiting for a captain")

            rows.append(i)

    with open("data/rides.csv", "w", newline="") as r:
        a = csv.writer(r)
        a.writerow(header)
        a.writerows(rows)


# Assign available captains to waiting rides
def assign_pending_rides():
    pending_rides = []

    with open("data/rides.csv", "r") as r:
        a = csv.reader(r)
        next(a)

        for i in a:
            if i[2] == "Pending" and i[7] == "Pending":
                pending_rides.append(i[0])

    for ride in pending_rides:
        assign_captain(ride)
