Multi-Level Parking Lot Manager

Python Application Programming – End-Term Practical Examination

Shoolini University
Programme: B.Tech Computer Science and Engineering 
Name: Kushiika Thukral
Registration Number: GF202564526
Group: P6
Question Set: P6-Q04


1. Project Overview

The Multi-Level Parking Lot Manager is a Python-based application designed to manage parking spaces for bikes and cars.

The application allocates available parking slots, maintains records of parked vehicles, processes vehicle entries and exits, calculates parking fees, and handles exceptional situations.

2. Problem Statement

To develop a ParkingLot class that manages separate parking slots for bikes and cars.

The system performs the following operations:

- Maintains separate parking slots for bikes and cars.
- Allocates the lowest-numbered available slot.
- Prevents duplicate vehicle entries.
- Raises an exception when the parking lot is full.
- Releases parking slots when vehicles exit.
- Calculates parking fees according to parking duration.
- Rounds partial hours upward, with a minimum charge of one hour.
- Calculates and displays total revenue.

3. Parking Slot Configuration

Bike Slots: B1, B2, B3, B4

Car Slots: C1, C2, C3

4. Parking Fee Structure

Vehicle Type| Fee
Bike| ₹10 per hour
Car| ₹30 per hour

Partial hours are rounded up using "math.ceil()". A minimum of one hour is charged.

5. Python Concepts Used

. Classes and Objects
. Constructors
. Functions and Methods
. Sets
. Dictionaries
. Conditional Statements
. Loops
. Exception Handling
. Custom Exceptions
. Mathematical Operations
. Time Conversion
. Object-Oriented Programming

6. Custom Exceptions

- "LotFullError": Raised when no parking slot of the required vehicle type is available.
- "DuplicateEntryError": Raised when a vehicle already parked attempts to enter again.
- "VehicleNotFoundError": Raised when an unknown vehicle attempts to exit.

7. How to Run the Project

Requirement: Python 3.x
No external Python libraries are required. The project uses Python's built-in "math" module.

Run the following command:

python GF202564526_P6-Q04.py

8. Important Program Results

- Event 5: LotFullError
- Event 6: DuplicateEntryError
- Event 10: VehicleNotFoundError
- Final slot allocated to HP14E5555: C1
- Total Revenue: ₹250

9. Follow-Up Questions

B1. Which events raised exceptions and which exception was raised? Which slot did HP14E5555 finally get?

- Event 5 raised "LotFullError" because all car slots were occupied.
- Event 6 raised "DuplicateEntryError" because HP14A1111 was already parked.
- Event 10 raised "VehicleNotFoundError" because HP14Z9999 was not present in the parking lot.

HP14E5555 finally received parking slot C1.

B2. Calculate the fee for HP14C3333 and the total revenue.

Entry Time: 09:30
Exit Time: 13:31
Duration: 241 minutes
Billable Hours: 5 hours
Rate: ₹30 per hour

Fee = 5 × 30 = ₹150

Total Revenue = ₹250

10. Conclusion

The Multi-Level Parking Lot Manager successfully manages parking operations for bikes and cars. It demonstrates the practical application of Python programming concepts, including classes, collections, custom exceptions, and fee calculations.

The program processes the given events successfully and calculates the final revenue as ₹250.
