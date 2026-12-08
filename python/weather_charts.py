"""
City Weather & Temperature Analyzer - Visualization (Matplotlib)
---------------------------------------------------------------
Draws two charts SIDE BY SIDE using plt.subplots(1, 2):
  Left  : BAR chart  - average temperature of each city
  Right : LINE chart - daily temperature trend of each city

Data is read from MySQL. If MySQL is not available, built-in sample data
(the same data as schema.sql) is used so the chart can still be shown.

Install:  pip install matplotlib mysql-connector-python
"""

import os
from collections import defaultdict

import matplotlib.pyplot as plt

# Same readings as database/schema.sql (used only if MySQL is unavailable)
SAMPLE_DATA = {
    "Karachi":   [33.5, 35.0, 36.2, 38.0, 41.0, 37.4, 34.8],
    "Lahore":    [38.0, 40.5, 42.0, 44.0, 43.2, 41.0, 39.5],
    "Islamabad": [34.0, 35.5, 37.0, 39.5, 38.2, 36.0, 33.8],
    "Hyderabad": [39.0, 40.2, 41.5, 43.0, 42.4, 40.0, 38.6],
}
SAMPLE_DATES = ["06-01", "06-02", "06-03", "06-04", "06-05", "06-06", "06-07"]


def load_from_mysql():
    """Return (dates, {city: [temps]}) read from the Daily_Weather table."""
    import mysql.connector
    from db_config import DB_CONFIG

    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT c.city_name, w.record_date, w.temperature
        FROM Daily_Weather w
        JOIN Cities c ON c.city_id = w.city_id
        ORDER BY w.record_date, c.city_id
    """)
    temps = defaultdict(dict)
    dates = []
    for city, date, temp in cursor.fetchall():
        label = date.strftime("%m-%d")
        if label not in dates:
            dates.append(label)
        temps[city][label] = float(temp)
    cursor.close()
    conn.close()

    # Turn into lists aligned with `dates` (None where a day is missing)
    data = {city: [by_day.get(d) for d in dates] for city, by_day in temps.items()}
    return dates, data


def load_data():
    try:
        dates, data = load_from_mysql()
        print("Loaded data from MySQL.")
        return dates, data
    except Exception as e:  # no MySQL server, wrong password, etc.
        print(f"MySQL not available ({e.__class__.__name__}) - using sample data.")
        return SAMPLE_DATES, SAMPLE_DATA


def draw_charts(dates, data, save_path):
    cities = list(data.keys())
    averages = [
        round(sum(t for t in temps if t is not None) /
              len([t for t in temps if t is not None]), 1)
        for temps in data.values()
    ]
    colors = ["#e4572e", "#f3a712", "#29335c", "#669bbc"]

    # One figure, 1 row x 2 columns -> two subplots side by side
    fig, (ax_bar, ax_line) = plt.subplots(1, 2, figsize=(13, 5))
    fig.suptitle("City Weather & Temperature Analyzer", fontsize=15, fontweight="bold")

    # ---- Left: BAR chart of average temperatures ----
    bars = ax_bar.bar(cities, averages, color=colors[:len(cities)])
    ax_bar.set_title("Average Temperature by City")
    ax_bar.set_ylabel("Temperature (°C)")
    ax_bar.set_ylim(min(averages) - 5, max(averages) + 3)
    ax_bar.bar_label(bars, fmt="%.1f°C", padding=3)
    ax_bar.grid(axis="y", alpha=0.3)

    # ---- Right: LINE chart of daily temperatures ----
    for (city, temps), color in zip(data.items(), colors):
        ax_line.plot(dates, temps, marker="o", linewidth=2, label=city, color=color)
    ax_line.axhline(40, color="red", linestyle="--", linewidth=1, label="Heatwave (40°C)")
    ax_line.set_title("Daily Temperature Trend")
    ax_line.set_xlabel("Date")
    ax_line.set_ylabel("Temperature (°C)")
    ax_line.legend(fontsize=9)
    ax_line.grid(alpha=0.3)

    plt.tight_layout()
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    plt.savefig(save_path, dpi=150)
    print(f"Chart saved to {save_path}")
    return fig


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "..", "charts", "city_temperatures.png")
    dates, data = load_data()
    draw_charts(dates, data, os.path.normpath(out))
    plt.show()
