-- =============================================================
--  City Weather & Temperature Analyzer  -  MySQL Database
--  Run this whole file in MySQL Workbench (or: mysql -u root -p < schema.sql)
-- =============================================================

DROP DATABASE IF EXISTS weather_analyzer;
CREATE DATABASE weather_analyzer;
USE weather_analyzer;

-- -------------------------------------------------------------
--  Table 1: Cities  (one row per city)
-- -------------------------------------------------------------
CREATE TABLE Cities (
    city_id    INT AUTO_INCREMENT PRIMARY KEY,
    city_name  VARCHAR(50)  NOT NULL UNIQUE,
    province   VARCHAR(50)  NOT NULL,
    latitude   DECIMAL(8,4),
    longitude  DECIMAL(8,4)
);

-- -------------------------------------------------------------
--  Table 2: Daily_Weather  (one reading per city per day)
--  city_id is a FOREIGN KEY that links each reading to a city
-- -------------------------------------------------------------
CREATE TABLE Daily_Weather (
    weather_id   INT AUTO_INCREMENT PRIMARY KEY,
    city_id      INT          NOT NULL,
    record_date  DATE         NOT NULL,
    temperature  DECIMAL(4,1) NOT NULL,   -- degrees Celsius
    humidity     INT          NOT NULL,   -- percent (0-100)
    FOREIGN KEY (city_id) REFERENCES Cities(city_id) ON DELETE CASCADE,
    UNIQUE (city_id, record_date)         -- no duplicate day for a city
);

-- -------------------------------------------------------------
--  Sample data
-- -------------------------------------------------------------
INSERT INTO Cities (city_name, province, latitude, longitude) VALUES
('Karachi',   'Sindh',              24.8607, 67.0011),
('Lahore',    'Punjab',             31.5204, 74.3587),
('Islamabad', 'Islamabad Capital',  33.6844, 73.0479),
('Hyderabad', 'Sindh',              25.3960, 68.3578);

INSERT INTO Daily_Weather (city_id, record_date, temperature, humidity) VALUES
-- Karachi (city_id 1)
(1, '2026-06-01', 33.5, 74), (1, '2026-06-02', 35.0, 72), (1, '2026-06-03', 36.2, 70),
(1, '2026-06-04', 38.0, 68), (1, '2026-06-05', 41.0, 65), (1, '2026-06-06', 37.4, 71),
(1, '2026-06-07', 34.8, 76),
-- Lahore (city_id 2)
(2, '2026-06-01', 38.0, 40), (2, '2026-06-02', 40.5, 38), (2, '2026-06-03', 42.0, 35),
(2, '2026-06-04', 44.0, 33), (2, '2026-06-05', 43.2, 36), (2, '2026-06-06', 41.0, 42),
(2, '2026-06-07', 39.5, 45),
-- Islamabad (city_id 3)
(3, '2026-06-01', 34.0, 45), (3, '2026-06-02', 35.5, 44), (3, '2026-06-03', 37.0, 40),
(3, '2026-06-04', 39.5, 38), (3, '2026-06-05', 38.2, 42), (3, '2026-06-06', 36.0, 50),
(3, '2026-06-07', 33.8, 55),
-- Hyderabad (city_id 4)
(4, '2026-06-01', 39.0, 52), (4, '2026-06-02', 40.2, 50), (4, '2026-06-03', 41.5, 48),
(4, '2026-06-04', 43.0, 45), (4, '2026-06-05', 42.4, 47), (4, '2026-06-06', 40.0, 53),
(4, '2026-06-07', 38.6, 56);

-- =============================================================
--  AGGREGATE QUERIES  (MAX, MIN, AVG)
-- =============================================================

-- Q1. Highest, lowest and average temperature for EACH city
SELECT  c.city_name,
        MAX(w.temperature)        AS max_temp,
        MIN(w.temperature)        AS min_temp,
        ROUND(AVG(w.temperature), 1) AS avg_temp,
        ROUND(AVG(w.humidity), 0)    AS avg_humidity
FROM    Cities c
JOIN    Daily_Weather w ON c.city_id = w.city_id
GROUP BY c.city_name
ORDER BY avg_temp DESC;

-- Q2. Summary for Karachi only
SELECT  MAX(temperature) AS karachi_max,
        MIN(temperature) AS karachi_min,
        ROUND(AVG(temperature), 1) AS karachi_avg
FROM    Daily_Weather
WHERE   city_id = (SELECT city_id FROM Cities WHERE city_name = 'Karachi');

-- Q3. Hottest day recorded across all cities
SELECT  c.city_name, w.record_date, w.temperature
FROM    Daily_Weather w
JOIN    Cities c ON c.city_id = w.city_id
WHERE   w.temperature = (SELECT MAX(temperature) FROM Daily_Weather);

-- Q4. Cities whose average temperature is above 37 C (HAVING filters groups)
SELECT  c.city_name, ROUND(AVG(w.temperature), 1) AS avg_temp
FROM    Cities c
JOIN    Daily_Weather w ON c.city_id = w.city_id
GROUP BY c.city_name
HAVING  AVG(w.temperature) > 37;

-- Q5. Daily average across all cities (national trend)
SELECT  record_date, ROUND(AVG(temperature), 1) AS avg_temp_all_cities
FROM    Daily_Weather
GROUP BY record_date
ORDER BY record_date;
