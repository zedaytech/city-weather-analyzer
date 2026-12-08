# City Weather & Temperature Analyzer

ICT Lab Project – Karachi Climate Awareness
**Group:** Sumania Rani · Sineha · Divin Kumar · Shaikh Bilal Zahid

## Project structure

```
frontend/   index.html (landing page), safety.html (safety tips + map), css/style.css
database/   schema.sql  – Cities & Daily_Weather tables, sample data, MAX/MIN/AVG queries
python/     db_config.py, weather_db.py (insert + query), weather_charts.py (Matplotlib)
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
   If MySQL is not running, `weather_charts.py` falls back to built-in sample data.

## Technologies
HTML5 · Bootstrap 5 · MySQL · Python 3 · mysql-connector-python · Matplotlib · MS Word · Git/GitHub
