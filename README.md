# RIDEX – Bike Ride Booking Management System

RIDEX is a Python-based console application designed to simulate a bike ride booking platform. It connects passengers with available captains and manages the complete ride-booking process through a menu-driven interface.

## Features

- **Passenger Management:** Registration, login, profile viewing, ride booking, cancellation, and ride history.
- **Captain Management:** Registration, login, availability management, ride acceptance/rejection, and earnings tracking.
- **Ride Management:** Automatic assignment of the first available captain and ride status management.
- **Fare Calculation:** Calculates ride fares at ₹10 per kilometre.
- **Admin Management:** Admin login, passenger and captain records, ride details, reports, and payment records.
- **CSV Storage:** Stores application data using CSV files.

## Technologies Used

- Python
- CSV Module
- OS Module
- Object-Oriented Programming (OOP)
- File Handling
- Exception Handling

## Project Structure

RIDEX/
│
├── main.py
├── passengers.py
├── captains.py
├── rides.py
├── fare.py
├── admin.py
│
└── data/
    ├── passengers.csv
    ├── captains.csv
    ├── rides.csv
    ├── payments.csv
    └── admin.csv

## Fare Calculation

The fare is calculated based on the distance travelled.

**Fare = Distance × ₹10**

Example: 20 KM × ₹10 = ₹200.

## Project Objective

The main objective of RIDEX is to apply Python programming concepts such as OOP, functions, modules, exception handling, file handling, and CSV operations in a practical project.

## Future Improvements

- Secure password hashing.
- Improved ride cancellation and reassignment.
- Database integration.
- GPS-based location tracking.
- Graphical user interface.


**RIDEX – Making Bike Ride Management Simple with Python.**
