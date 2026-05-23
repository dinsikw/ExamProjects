#1-3: Логи поездок

trip_logs = []

trip1 = {"bike_id": 1, "start": "2026-05-10 10:15", "minutes": 25}
trip2 = {"bike_id": 2, "start": "2026-05-10 11:00", "minutes": 40}
trip3 = {"bike_id": 1, "start": "2026-05-11 09:30", "minutes": 15}

trip_logs.append(trip1)
trip_logs.append(trip2)
trip_logs.append(trip3)

print("Список всех поездок:")
for trip in trip_logs:
    print(f"Велосипед №{trip['bike_id']} поехал в {trip['start']} на {trip['minutes']} минут.")
