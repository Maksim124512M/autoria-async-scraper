# 🚗 Auto.ria Data Scraping & Market Analytics Dashboard

A high-performance, asynchronous web scraping and data analytics solution. This project extracts real-time vehicle listings from a major automotive marketplace (Auto.ria), processes and sanitizes the data, and visualizes market metrics through an interactive Streamlit web dashboard.

## 🌟 Key Features

* **Asynchronous Scraper:** Built with `HTTPX` and `Asyncio` to perform concurrent network requests, extraction of 50+ pages of search data occurs in under 20 seconds.
* **Fault-Tolerant Parsing:** Implemented robust per-card isolation and strict length validation. Missing attributes (e.g., missing gearbox types or cities) are handled dynamically via ternary operations, avoiding data-shifting issues.
* **Advanced Data Cleaning:** Leveraged `Pandas` regex engines to strip out regional symbols and non-breaking spaces (`\xa0`), casting dirty text inputs into clean numerical types (`int`) for precise math processing.
* **Interactive Analytical Dashboard:** An elegant `Streamlit` web interface featuring global metrics (Total listings, Average Market Price, Minimum Price) and dynamic sidebar model filtering.

## 🛠️ Tech Stack

* **Language:** Python 3.12
* **Scraping & Async:** HTTPX, BeautifulSoup4, Asyncio
* **Data Engineering:** Pandas
* **Web UI & Analytics:** Streamlit

## 📂 Project Structure

* `main.py` — The asynchronous web scraping engine that outputs `cars.csv`.
* `app.py` — The Streamlit application handling calculations and UI rendering.
* `cars.csv` — Sanitized dataset (using `utf-8-sig` encoding for Excel compatibility).

## Project link
https://autoria-async-scraper-fgefwt5hykjjysmxxdwd8p.streamlit.app/