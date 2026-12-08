# City Weather & Temperature Analyzer

ICT Lab Project – Karachi Climate Awareness
**Group:** Sumania Rani · Sineha · Divin Kumar · Shaikh Bilal Zahid

- **Live website:** https://zedaytech.github.io/city-weather-analyzer/frontend/index.html
- **Project report:** [report/Project_Report.docx](report/Project_Report.docx)

## Project structure

```
frontend/   index.html (landing page), safety.html (safety tips + map), css/style.css
database/   schema.sql  – Cities & Daily_Weather tables, real June 2026 data, MAX/MIN/AVG queries
data/       real_weather.csv – raw data downloaded from Open-Meteo
python/     db_config.py (shared settings), db_local.example.py (password template),
            fetch_real_data.py, setup_database.py,
            weather_db.py (insert + query), weather_charts.py (Matplotlib)
charts/     city_temperatures.png – generated bar + line chart
screenshots/ MySQL Workbench screenshots used in the report
report/     Project_Report.docx, make_report.py
```

---

## Team setup guide (do this once on your own laptop)

### Step 1 – Install the tools
| Tool | Where to get it | Notes |
|---|---|---|
| Python 3 | python.org/downloads | Tick **"Add Python to PATH"** during install |
| MySQL Server 8.4 | dev.mysql.com/downloads/mysql | Choose **Development Computer**, port **3306**; pick a **root password** and write it down |
| MySQL Workbench | dev.mysql.com/downloads/workbench | To look at the tables |
| Git | git-scm.com | Default options are fine |
| VS Code | code.visualstudio.com | Install the **Live Server** and **Python** extensions |

### Step 2 – Get the project
```
git clone https://github.com/zedaytech/city-weather-analyzer.git
cd city-weather-analyzer
```
(No Git? On the GitHub page click **Code → Download ZIP** and unzip it.)

### Step 3 – Install the Python libraries
```
pip install mysql-connector-python matplotlib python-docx
```

### Step 4 – Add YOUR MySQL password (private)
1. In the `python` folder, copy `db_local.example.py` and name the copy **`db_local.py`**.
2. Open `db_local.py` and replace `your_mysql_password` with your own MySQL root password.

`db_local.py` is in `.gitignore`, so **Git never uploads it** – your password stays on your laptop.
Do **not** put your password in `db_config.py`; that file is shared on GitHub.

### Step 5 – Create the database
```
cd python
python setup_database.py
```
This creates the `weather_analyzer` database with all 120 real readings and prints the MAX/MIN/AVG results.

### Step 6 – Run the project
```
python weather_db.py        # menu: insert reading / show summary / show readings
python weather_charts.py    # draws the side-by-side bar + line charts
```
For the website, open `frontend/index.html` in VS Code and click **Go Live** (bottom-right).

### Step 7 – Share your changes (collaborators only)
```
git pull                         # get everyone else's latest work first
git add .
git commit -m "Describe what you changed"
git push
```
Always `git pull` before you start working, so you don't overwrite a teammate's changes.

---

## Data
Real daily weather for 1–30 June 2026 (daily high temperature and mean humidity) from the
[Open-Meteo Historical Weather API](https://open-meteo.com/) (CC BY 4.0). To download it again:
```
cd python
python fetch_real_data.py     # downloads data, updates schema.sql
python setup_database.py      # reloads MySQL
```
If MySQL is not running, `weather_charts.py` reads `data/real_weather.csv` instead.

## Technologies
HTML5 · Bootstrap 5 · MySQL · Python 3 · mysql-connector-python · Matplotlib · MS Word · Git/GitHub
