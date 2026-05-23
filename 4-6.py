#4-6: Функции и класс BikeRental
class BikeRental:
    def __init__(self):
        # 1-3
        self.trip_logs = []

    def add_trip(self, bike_id, start, minutes):
        new_trip = {
            "bike_id": bike_id,
            "start": start,
            "minutes": minutes
        }
        self.trip_logs.append(new_trip)

    def show_trips(self):
        for trip in self.trip_logs:
            print(f"Велосипед №{trip['bike_id']} | Старт: {trip['start']} | Время: {trip['minutes']}")

my_rental = BikeRental()
my_rental.add_trip(1, "2026-05-10 10:15", 25)
my_rental.add_trip(2, "2026-05-10 11:00", 40)

print("Данные из класса:")
my_rental.show_trips()
