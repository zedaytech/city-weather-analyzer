"""
City Weather & Temperature Analyzer - Visualization (Matplotlib)
---------------------------------------------------------------
Draws two charts SIDE BY SIDE using plt.subplots(1, 2):
  Left  : BAR chart  - average daily high temperature of each city
  Right : LINE chart - daily high temperature trend of each city

Data is real weather for June 2026 from Open-Meteo (see fetch_real_data.py).
It is read from MySQL. If MySQL is not available, the same data is read from
data/real_weather.csv so the chart can still be shown.

Install:  pip install matplotlib mysql-connector-python
"""

import csv
import os
from collections import defaultdict
from datetime import date

import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(HERE, "..", "data", "real_weather.csv")


def group_rows(rows):
    """rows = [(city, date_obj, temp)] -> (sorted dates, {city: [temps aligned with dates]})"""
    temps = defaultdict(dict)
    for city, day, temp in rows:
        temps[city][day] = float(temp)
    dates = sorted({day for by_day in temps.values() for day in by_day})
    data = {city: [by_day.get(d) for d in dates] for city, by_day in temps.items()}
    return dates, data


def load_from_mysql():
    import mysql.connector
    from db_config import DB_CONFIG

    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT c.city_name, w.record_date, w.temperature
        FROM Daily_Weather w
        JOIN Cities c ON c.city_id = w.city_id
        ORDER BY c.city_id, w.record_date
    """)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return group_rows(rows)


def load_from_csv():
    with open(CSV_PATH, encoding="utf-8") as f:
        rows = [(r["city_name"], date.fromisoformat(r["record_date"]), r["temperature"])
                for r in csv.DictReader(f)]
    return group_rows(rows)


def load_data():
    try:
        dates, data = load_from_mysql()
        print("Loaded data from MySQL.")
    except Exception as e:  # no MySQL server, wrong password, etc.
        print(f"MySQL not available ({e.__class__.__name__}) - reading {os.path.basename(CSV_PATH)}.")
        dates, data = load_from_csv()
    return dates, data


def draw_charts(dates, data, save_path):
    cities = list(data.keys())
    averages = []
    for temps in data.values():
        valid = [t for t in temps if t is not None]
        averages.append(round(sum(valid) / len(valid), 1))
    colors = ["#e4572e", "#f3a712", "#29335c", "#669bbc"]

    # One figure, 1 row x 2 columns -> two subplots side by side
    fig, (ax_bar, ax_line) = plt.subplots(1, 2, figsize=(14, 5.5),
                                          gridspec_kw={"width_ratios": [1, 1.6]})
    period = f"{dates[0]:%d %b} - {dates[-1]:%d %b %Y}"
    fig.suptitle(f"City Weather & Temperature Analyzer  ({period}, real data: Open-Meteo)",
                 fontsize=14, fontweight="bold")

    # ---- Left: BAR chart of average daily highs ----
    bars = ax_bar.bar(cities, averages, color=colors[:len(cities)])
    ax_bar.set_title("Average Daily High by City")
    ax_bar.set_ylabel("Temperature (°C)")
    ax_bar.set_ylim(min(averages) - 5, max(averages) + 3)
    ax_bar.bar_label(bars, fmt="%.1f°C", padding=3)
    ax_bar.grid(axis="y", alpha=0.3)

    # ---- Right: LINE chart of daily highs ----
    for (city, temps), color in zip(data.items(), colors):
        ax_line.plot(dates, temps, marker="o", markersize=3, linewidth=2,
                     label=city, color=color)
    ax_line.axhline(40, color="red", linestyle="--", linewidth=1, label="Heatwave (40°C)")
    ax_line.set_title("Daily High Temperature Trend")
    ax_line.set_xlabel("Date")
    ax_line.set_ylabel("Temperature (°C)")
    ax_line.set_xticks(dates[::3])
    ax_line.set_xticklabels([f"{d:%d %b}" for d in dates[::3]], rotation=45, ha="right")
    ax_line.legend(fontsize=9, loc="upper right", ncol=2)
    ax_line.grid(alpha=0.3)

    plt.tight_layout()
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    plt.savefig(save_path, dpi=150)
    print(f"Chart saved to {save_path}")
    return fig


if __name__ == "__main__":
    out = os.path.normpath(os.path.join(HERE, "..", "charts", "city_temperatures.png"))
    dates, data = load_data()
    draw_charts(dates, data, out)
    plt.show()
