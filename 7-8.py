import json

class BikeRental:
    def __init__(self):
        self.trip_logs = []

    def add_trip(self, bike_id, start, minutes):
        self.trip_logs.append({"bike_id": bike_id, "start": start, "minutes": minutes})

    #7-8: Генератор поездок по велосипеду
    def get_trips_for_bike(self, bike_id):
        for trip in self.trip_logs:
            if trip["bike_id"] == bike_id:
                yield trip

    #7-8: Работа с JSON
    def save_data(self):
        with open("data.json", "w") as file:
            json.dump(self.trip_logs, file)
        print("Данные сохранены в JSON")

    def load_data(self):
        with open("data.json", "r") as file:
            self.trip_logs = json.load(file)
        print("Данные загружены из JSON")

my_rental = BikeRental()
my_rental.add_trip(1, "2026-05-10 10:15", 25)
my_rental.add_trip(1, "2026-05-11 09:30", 15)

my_rental.save_data()

print("\nПроверка генератора (Велосипед №1):")
for trip in my_rental.get_trips_for_bike(1):
    print(trip)
