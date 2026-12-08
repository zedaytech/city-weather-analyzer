# City Weather & Temperature Analyzer

ICT Lab Project – Karachi Climate Awareness
**Group:** Sumania Rani · Sineha · Divin Kumar · Shaikh Bilal Zahid

## Project structure

```
frontend/   index.html (landing page), safety.html (safety tips + map), css/style.css
database/   schema.sql  – Cities & Daily_Weather tables, real June 2026 data, MAX/MIN/AVG queries
data/       real_weather.csv – raw data downloaded from Open-Meteo
python/     db_config.py, fetch_real_data.py, setup_database.py,
            weather_db.py (insert + query), weather_charts.py (Matplotlib)
charts/     city_temperatures.png – generated bar + line chart
report/     Project_Report.docx, make_report.py
```

## How to run

1. **Website** – open `frontend/index.html` in a browser (needs internet for Bootstrap CDN and map).
2. **Database** – open `database/schema.sql` in MySQL Workbench and run it (⚡ Execute All).
3. **Python**
   ```
   pip install mysql-connector-python matplotlib
   ```
   Put your MySQL password in `python/db_config.py`, then:
   ```
   cd python
   python weather_db.py        # menu: insert reading / show summary / show readings
   python weather_charts.py    # draws side-by-side bar + line charts
   ```
   If MySQL is not running, `weather_charts.py` reads `data/real_weather.csv` instead.

## Data
Real daily weather for 1–30 June 2026 (daily high temperature and mean humidity) from the
[Open-Meteo Historical Weather API](https://open-meteo.com/) (CC BY 4.0). To download it again:
```
cd python
python fetch_real_data.py     # downloads data, updates schema.sql
python setup_database.py      # reloads MySQL
```

## Technologies
HTML5 · Bootstrap 5 · MySQL · Python 3 · mysql-connector-python · Matplotlib · MS Word · Git/GitHub
