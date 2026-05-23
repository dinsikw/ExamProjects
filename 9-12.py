import json
import pandas as pd


class BikeRental:
    def __init__(self):
        self.trip_logs = []

    def add_trip(self, bike_id, start, minutes):
        self.trip_logs.append({"bike_id": bike_id, "start": start, "minutes": minutes})

    def get_trips_for_bike(self, bike_id):
        for trip in self.trip_logs:
            if trip["bike_id"] == bike_id:
                yield trip

    def save_data(self):
        with open("data.json", "w") as file:
            json.dump(self.trip_logs, file)

    def load_data(self):
        with open("data.json", "r") as file:
            self.trip_logs = json.load(file)

    #9-12: Pandas: groupby и средняя длительность
    def get_average_duration(self):
        df = pd.DataFrame(self.trip_logs)

        df['day'] = df['start'].str[:10]

        grouped_data = df.groupby(['bike_id', 'day'])['minutes'].mean()

        return grouped_data.reset_index()


my_rental = BikeRental()
my_rental.add_trip(1, "2026-05-10 10:15", 20)
my_rental.add_trip(1, "2026-05-10 14:00", 40) 
my_rental.add_trip(2, "2026-05-10 11:00", 60)

print("Среднее время поездки (Pandas):")
print(my_rental.get_average_duration())
