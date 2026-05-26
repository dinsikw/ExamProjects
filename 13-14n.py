import pandas as pd
import matplotlib.pyplot as plt
from flask import Flask, jsonify, send_file


class BikeRental:
    def __init__(self):
        self.trip_logs = []

    def add_trip(self, bike_id, start, minutes):
        self.trip_logs.append({"bike_id": bike_id, "start": start, "minutes": minutes})

    def get_average_duration(self):
        df = pd.DataFrame(self.trip_logs)
        df['day'] = df['start'].str[:10]
        return df.groupby(['bike_id', 'day'])['minutes'].mean().reset_index()

    #13-14: График загрузки парка
    def create_chart(self):
        df = pd.DataFrame(self.trip_logs)
        df['day'] = df['start'].str[:10]
        daily_sum = df.groupby('day')['minutes'].sum()

        plt.figure(figsize=(8, 5))
        daily_sum.plot(kind='bar', color='skyblue', edgecolor='black')
        plt.title('Загрузка парка по дням', fontsize=14)
        plt.xlabel('Дата поездки', fontsize=12)
        plt.ylabel('Суммарное время (мин)', fontsize=12)

        plt.xticks(rotation=45, ha='right')

        plt.tight_layout()

        file_name = "chart.png"
        plt.savefig(file_name)
        plt.close()

        return file_name


my_rental = BikeRental()
my_rental.add_trip(1, "2026-05-10 10:00", 30)
my_rental.add_trip(2, "2026-05-10 11:30", 45)
my_rental.add_trip(1, "2026-05-11 09:00", 20)

#13-14: API проката (на Flask)
app = Flask(__name__)


@app.route('/api/stats')
def get_stats():
    stats = my_rental.get_average_duration()
    return jsonify(stats.to_dict(orient='records'))


@app.route('/api/chart')
def get_chart():
    file_path = my_rental.create_chart()
    return send_file(file_path, mimetype='image/png')


if __name__ == '__main__':
    print("Сервер API готов к запуску!")
    app.run(port=5000)
