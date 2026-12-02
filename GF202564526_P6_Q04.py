#!/usr/bin/env python
# coding: utf-8

# In[1]:


import math

# Custom Exceptions

class LotFullError(Exception):
    pass

class DuplicateEntryError(Exception):
    pass

class VehicleNotFoundError(Exception):
    pass


# In[6]:


import math

class LotFullError(Exception):
    pass

class DuplicateEntryError(Exception):
    pass

class VehicleNotFoundError(Exception):
    pass


class ParkingLot:

    def __init__(self):
        self.bike_slots = {"B1", "B2", "B3", "B4"}
        self.car_slots = {"C1", "C2", "C3"}
        self.parked_vehicles = {}
        self.total_revenue = 0

    def time_to_minutes(self, time_text):
        hours, minutes = map(int, time_text.split(":"))
        return hours * 60 + minutes

    def park(self, vehicle_no, vehicle_type, time):

        if vehicle_no in self.parked_vehicles:
            raise DuplicateEntryError(f"{vehicle_no} is already parked!")

        vehicle_type = vehicle_type.lower()

        if vehicle_type == "bike":
            if not self.bike_slots:
                raise LotFullError("No bike slots available!")
            slot = min(self.bike_slots)
            self.bike_slots.remove(slot)

        elif vehicle_type == "car":
            if not self.car_slots:
                raise LotFullError("No car slots available!")
            slot = min(self.car_slots)
            self.car_slots.remove(slot)

        else:
            raise ValueError("Invalid vehicle type!")

        self.parked_vehicles[vehicle_no] = (slot, time, vehicle_type)
        print(f"{vehicle_no} parked successfully in {slot}")

    def exit(self, vehicle_no, time):

        if vehicle_no not in self.parked_vehicles:
            raise VehicleNotFoundError(f"{vehicle_no} is not parked!")

        slot, entry_time, vehicle_type = self.parked_vehicles[vehicle_no]

        entry_minutes = self.time_to_minutes(entry_time)
        exit_minutes = self.time_to_minutes(time)

        duration = exit_minutes - entry_minutes
        billed_hours = max(1, math.ceil(duration / 60))

        rate = 10 if vehicle_type == "bike" else 30
        fee = billed_hours * rate

        if vehicle_type == "bike":
            self.bike_slots.add(slot)
        else:
            self.car_slots.add(slot)

        del self.parked_vehicles[vehicle_no]

        self.total_revenue += fee

        print(f"{vehicle_no} exited from {slot}. "
              f"Duration: {billed_hours} billed hours. Fee: Rs.{fee}")

        return fee


# In[3]:


def park(self, vehicle_no, vehicle_type, time):

        if vehicle_no in self.parked_vehicles:
            raise DuplicateEntryError(
                f"{vehicle_no} is already parked!"
            )

        if vehicle_type.lower() == "bike":

            if not self.bike_slots:
                raise LotFullError("No bike slots available!")

            slot = min(self.bike_slots)
            self.bike_slots.remove(slot)

        elif vehicle_type.lower() == "car":

            if not self.car_slots:
                raise LotFullError("No car slots available!")

            slot = min(self.car_slots)
            self.car_slots.remove(slot)

        else:
            raise ValueError("Invalid vehicle type!")

        self.parked_vehicles[vehicle_no] = (
            slot, time, vehicle_type.lower()
        )

        print(f"{vehicle_no} parked successfully in {slot}")


# In[4]:


def exit(self, vehicle_no, time):

        if vehicle_no not in self.parked_vehicles:
            raise VehicleNotFoundError(
                f"{vehicle_no} is not parked!"
            )

        slot, entry_time, vehicle_type = (
            self.parked_vehicles[vehicle_no]
        )

        entry_minutes = self.time_to_minutes(entry_time)
        exit_minutes = self.time_to_minutes(time)

        duration = exit_minutes - entry_minutes

        hours = max(1, math.ceil(duration / 60))

        if vehicle_type == "bike":
            rate = 10
        else:
            rate = 30

        fee = hours * rate

        if vehicle_type == "bike":
            self.bike_slots.add(slot)
        else:
            self.car_slots.add(slot)

        del self.parked_vehicles[vehicle_no]

        self.total_revenue += fee

        print(
            f"{vehicle_no} exited from {slot}. "
            f"Duration: {hours} billed hours. Fee: Rs.{fee}"
        )

        return fee


# In[7]:


parking = ParkingLot()

events = [
    ("park", "HP14A1111", "car", "09:05"),
    ("park", "HP14B2222", "bike", "09:10"),
    ("park", "HP14C3333", "car", "09:30"),
    ("park", "HP14D4444", "car", "09:45"),
    ("park", "HP14E5555", "car", "10:00"),
    ("park", "HP14A1111", "car", "10:05"),
    ("exit", "HP14A1111", "11:20"),
    ("park", "HP14E5555", "car", "11:25"),
    ("exit", "HP14B2222", "09:40"),
    ("exit", "HP14Z9999", "12:00"),
    ("exit", "HP14C3333", "13:31")
]

print("MULTI-LEVEL PARKING LOT MANAGER")
print("--------------------------------")

for event in events:

    try:

        if event[0] == "park":

            _, vehicle_no, vehicle_type, time = event

            parking.park(
                vehicle_no, vehicle_type, time
            )

        elif event[0] == "exit":

            _, vehicle_no, time = event

            parking.exit(vehicle_no, time)

    except LotFullError as e:
        print("LotFullError:", e)

    except DuplicateEntryError as e:
        print("DuplicateEntryError:", e)

    except VehicleNotFoundError as e:
        print("VehicleNotFoundError:", e)


print("--------------------------------")
print("TOTAL REVENUE: Rs.", parking.total_revenue)


# In[ ]:




