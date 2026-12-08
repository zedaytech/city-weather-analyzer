"""Generates Project_Report.docx (run: python make_report.py)."""
import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

HERE = os.path.dirname(os.path.abspath(__file__))
CHART = os.path.join(HERE, "..", "charts", "city_temperatures.png")
SHOTS = os.path.join(HERE, "..", "screenshots")
REPO = "https://github.com/zedaytech/city-weather-analyzer"
SITE = "https://zedaytech.github.io/city-weather-analyzer/frontend/index.html"

doc = Document()
style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(11)


def para(text, bold=False, size=None, align=None, color=None):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = bold
    if size:
        r.font.size = Pt(size)
    if color:
        r.font.color.rgb = RGBColor(*color)
    if align:
        p.alignment = align
    return p


def bullets(items):
    for i in items:
        doc.add_paragraph(i, style="List Bullet")


def code(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.font.name = "Consolas"
    r.font.size = Pt(9)
    return p


def figure(path, caption, width=6.3):
    if os.path.exists(path):
        doc.add_picture(path, width=Inches(width))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        para(caption, False, 9, WD_ALIGN_PARAGRAPH.CENTER)


def table(header, rows):
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Light Grid Accent 1"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(header):
        t.rows[0].cells[i].text = h
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = str(v)
    doc.add_paragraph()


# ---------------- Title page ----------------
for _ in range(5):
    doc.add_paragraph()
para("ICT Lab Project Report", True, 16, WD_ALIGN_PARAGRAPH.CENTER, (90, 90, 90))
para("City Weather & Temperature Analyzer", True, 28, WD_ALIGN_PARAGRAPH.CENTER, (179, 18, 23))
para("Karachi Climate Awareness", False, 16, WD_ALIGN_PARAGRAPH.CENTER)
doc.add_paragraph()
para("Group Members", True, 13, WD_ALIGN_PARAGRAPH.CENTER)
for m in ["Sumania Rani", "Sineha", "Divin Kumar", "Shaikh Bilal Zahid"]:
    para(m, False, 12, WD_ALIGN_PARAGRAPH.CENTER)
doc.add_paragraph()
para("Submitted to: ____________________", False, 12, WD_ALIGN_PARAGRAPH.CENTER)
para("Date: ____________________", False, 12, WD_ALIGN_PARAGRAPH.CENTER)
doc.add_page_break()

# ---------------- 1. Introduction ----------------
doc.add_heading("1. Introduction", 1)
doc.add_paragraph(
    "Karachi is Pakistan's largest city and faces rising temperatures, high humidity and "
    "deadly heatwaves. The City Weather & Temperature Analyzer is a small information "
    "system that stores daily weather readings for several cities, calculates summary "
    "statistics, visualizes temperatures, and presents climate awareness information "
    "to citizens through a responsive website.")

doc.add_heading("1.1 Objectives", 2)
bullets([
    "Build a responsive Karachi climate awareness website using HTML and Bootstrap.",
    "Design a MySQL database with Cities and Daily_Weather tables.",
    "Use MAX(), MIN() and AVG() aggregate queries to summarize weather data.",
    "Write a Python program that inserts new readings and queries summaries from MySQL.",
    "Visualize city temperatures with Matplotlib side-by-side bar and line charts.",
    "Document the project in MS Word and manage all files with Git and GitHub.",
])

doc.add_heading("1.2 Tools & Technologies", 2)
table(["Area", "Technology"], [
    ["Frontend", "HTML5, CSS3, Bootstrap 5, Bootstrap Icons, OpenStreetMap"],
    ["Database", "MySQL 8 (MySQL Workbench)"],
    ["Backend / Scripting", "Python 3, mysql-connector-python"],
    ["Data Visualization", "Matplotlib"],
    ["Documentation", "Microsoft Word"],
    ["Version Control", "Git, GitHub"],
])

# ---------------- 2. System overview ----------------
doc.add_heading("2. System Overview", 1)
doc.add_paragraph(
    "Weather readings are stored in MySQL. The Python program adds new readings and "
    "prints summaries. The Matplotlib script reads the same data to draw charts, and the "
    "chart image is displayed on the website.")
code("  User --> Python (weather_db.py) --> MySQL database (weather_analyzer)\n"
     "                                         |\n"
     "  Matplotlib (weather_charts.py) <-------+\n"
     "        |\n"
     "        v\n"
     "  charts/city_temperatures.png --> Website (index.html)")

doc.add_heading("2.1 Project Folder Structure", 2)
code("city-weather-analyzer/\n"
     "├── frontend/        index.html, safety.html, css/style.css\n"
     "├── database/        schema.sql\n"
     "├── python/          db_config.py, setup_database.py, weather_db.py,\n"
     "│                    weather_charts.py\n"
     "├── charts/          city_temperatures.png\n"
     "├── screenshots/     MySQL Workbench screenshots\n"
     "├── report/          Project_Report.docx\n"
     "└── README.md")

# ---------------- 3. Frontend ----------------
doc.add_heading("3. Frontend (HTML / Bootstrap)", 1)
doc.add_heading("3.1 Landing Page (index.html)", 2)
bullets([
    "Responsive navbar that collapses into a menu button on mobile phones.",
    "Hero section with a red Bootstrap alert acting as a heatwave weather alert banner.",
    "Today card showing current temperature and 'feels like' value.",
    "Four key climate metric cards: Max, Min, Average Temperature and Average Humidity.",
    "City comparison table and the Matplotlib chart image.",
])
doc.add_heading("3.2 Safety Tips & Location Map (safety.html)", 2)
bullets([
    "Six safety tip cards (hydration, peak hours, clothing, heatstroke signs, etc.).",
    "Emergency numbers: Edhi 115, Rescue 1122, Chhipa 1020.",
    "Bootstrap accordion with first-aid steps for heatstroke.",
    "Embedded OpenStreetMap map of Karachi inside a responsive 16:9 frame.",
])
doc.add_paragraph(
    "Responsiveness comes from the Bootstrap grid: classes such as col-sm-6 col-lg-3 "
    "show four cards per row on laptops, two on tablets and one on phones.")

# ---------------- 4. Database ----------------
doc.add_heading("4. MySQL Database", 1)
doc.add_heading("4.1 Cities Table", 2)
table(["Column", "Type", "Description"], [
    ["city_id", "INT, PK, AUTO_INCREMENT", "Unique city number"],
    ["city_name", "VARCHAR(50), UNIQUE", "Name of city"],
    ["province", "VARCHAR(50)", "Province"],
    ["latitude / longitude", "DECIMAL(8,4)", "Location"],
])
doc.add_heading("4.2 Daily_Weather Table", 2)
table(["Column", "Type", "Description"], [
    ["weather_id", "INT, PK, AUTO_INCREMENT", "Unique reading number"],
    ["city_id", "INT, FOREIGN KEY", "Links to Cities.city_id"],
    ["record_date", "DATE", "Date of reading"],
    ["temperature", "DECIMAL(4,1)", "Temperature in °C"],
    ["humidity", "INT", "Humidity in %"],
])
doc.add_paragraph(
    "Relationship: one city has many daily readings (one-to-many). A UNIQUE(city_id, "
    "record_date) constraint stops two readings for the same city on the same day.")

doc.add_heading("4.3 Aggregate Query", 2)
code("SELECT c.city_name,\n"
     "       MAX(w.temperature) AS max_temp,\n"
     "       MIN(w.temperature) AS min_temp,\n"
     "       ROUND(AVG(w.temperature),1) AS avg_temp\n"
     "FROM Cities c JOIN Daily_Weather w ON c.city_id = w.city_id\n"
     "GROUP BY c.city_name ORDER BY avg_temp DESC;")
doc.add_paragraph("Result on sample data (1–7 June 2026):")
table(["City", "Max °C", "Min °C", "Avg °C", "Avg Humidity"], [
    ["Lahore", "44.0", "38.0", "41.2", "38%"],
    ["Hyderabad", "43.0", "38.6", "40.7", "50%"],
    ["Karachi", "41.0", "33.5", "36.6", "71%"],
    ["Islamabad", "39.5", "33.8", "36.3", "45%"],
])
doc.add_paragraph(
    "MAX() returns the largest value, MIN() the smallest and AVG() the mean of a column. "
    "GROUP BY makes them calculate separately for each city. Other queries in schema.sql "
    "find the hottest day overall and use HAVING to list cities with average above 37 °C.")

doc.add_heading("4.4 Running the Queries in MySQL Workbench", 2)
doc.add_paragraph(
    "The database was created on MySQL Community Server 8.4 and checked in MySQL Workbench "
    "using a connection to root@localhost:3306.")
figure(os.path.join(SHOTS, "workbench_cities.jpg"), "Figure 1: SELECT * FROM cities")
figure(os.path.join(SHOTS, "workbench_daily_weather.jpg"),
       "Figure 2: SELECT * FROM daily_weather (29 readings)")
figure(os.path.join(SHOTS, "workbench_summary_query.jpg"),
       "Figure 3: MAX / MIN / AVG summary query result")
doc.add_paragraph(
    "Note: Karachi's average in Figure 3 is 36.9 °C instead of 36.6 °C because a new reading "
    "for 8 June 2026 (39.5 °C, 70%) was inserted using the Python program (section 5). "
    "This shows the aggregate functions update automatically when new data is added.")

# ---------------- 5. Python ----------------
doc.add_heading("5. Python + MySQL Integration", 1)
doc.add_paragraph(
    "weather_db.py uses the mysql-connector-python library to connect to the database. "
    "It shows a menu with options to insert a new reading, display a MAX/MIN/AVG summary "
    "for every city, and list all readings for a chosen city.")
bullets([
    "mysql.connector.connect() opens the connection using settings from db_config.py.",
    "cursor.execute() runs SQL; %s placeholders prevent SQL injection.",
    "conn.commit() saves an INSERT permanently; rollback() undoes it on error.",
    "cursor.fetchall() returns query results as a list of rows.",
])
doc.add_paragraph("Sample output of option 2:")
code("City             Max     Min     Avg  Humidity    Days\n"
     "------------------------------------------------------\n"
     "Lahore          44.0    38.0    41.2       38%       7\n"
     "Hyderabad       43.0    38.6    40.7       50%       7\n"
     "Karachi         41.0    33.5    36.6       71%       7\n"
     "Islamabad       39.5    33.8    36.3       45%       7")
doc.add_paragraph("Inserting a new reading with option 1:")
code("Enter city id: 1\n"
     "Enter date (YYYY-MM-DD): 2026-06-08\n"
     "Enter temperature (C): 39.5\n"
     "Enter humidity (%): 70\n"
     "Reading saved (row id 29).")

# ---------------- 6. Visualization ----------------
doc.add_heading("6. Data Visualization with Matplotlib", 1)
doc.add_paragraph(
    "weather_charts.py reads temperatures from MySQL and uses plt.subplots(1, 2) to create "
    "one figure with two charts side by side. The left bar chart compares average "
    "temperature per city; the right line chart shows the daily trend with a dashed red "
    "line marking the 40 °C heatwave level.")
figure(CHART, "Figure 4: Side-by-side bar and line charts of city temperatures")
doc.add_paragraph(
    "Observation: Lahore and Hyderabad are the hottest cities, while Karachi has lower "
    "temperatures but much higher humidity, which makes it feel hotter than the thermometer "
    "shows. All cities peaked around 4–5 June.")

# ---------------- 7. Git ----------------
doc.add_heading("7. Version Control (Git & GitHub)", 1)
doc.add_paragraph("All project files were tracked with Git and pushed to GitHub.")
para("Repository: " + REPO)
para("Live website (GitHub Pages): " + SITE)
doc.add_paragraph("Commit history:")
table(["#", "Commit message"], [
    ["1", "Initial commit: project README and .gitignore"],
    ["2", "Add MySQL schema with Cities and Daily_Weather tables"],
    ["3", "Add responsive landing page and safety/map page"],
    ["4", "Add Python script to insert and query weather data"],
    ["5", "Add Matplotlib bar and line chart visualization"],
    ["6", "Add MS Word project report"],
    ["7", "Add setup script that creates the database from schema.sql"],
    ["8", "Add MySQL Workbench screenshots to project report"],
])
code("git init\ngit add .\ngit commit -m \"message\"\n"
     "git remote add origin https://github.com/zedaytech/city-weather-analyzer.git\n"
     "git push -u origin main")

# ---------------- 8. Conclusion ----------------
doc.add_heading("8. Conclusion", 1)
doc.add_paragraph(
    "This project combined web design, databases, programming and data visualization into "
    "one working system. We learned how to build responsive pages with Bootstrap, design "
    "related tables in MySQL, summarize data with aggregate functions, connect Python to a "
    "database, plot charts with Matplotlib and collaborate using Git.")
doc.add_heading("8.1 Future Improvements", 2)
bullets([
    "Fetch live weather from an online weather API instead of manual entry.",
    "Show charts and metrics on the website dynamically from the database.",
    "Send SMS/email alerts when temperature crosses 40 °C.",
])

out = os.path.join(HERE, "Project_Report.docx")
doc.save(out)
print("Saved", out)
