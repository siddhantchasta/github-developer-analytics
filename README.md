# GitHub Developer Intelligence Dashboard

![Python](https://img.shields.io/badge/Python-3.x-blue)
![API](https://img.shields.io/badge/Data-GitHub%20API-black)
![SQL](https://img.shields.io/badge/Database-SQLite-lightgrey)
![Framework](https://img.shields.io/badge/Framework-Streamlit-red)
![Visualization](https://img.shields.io/badge/Visualization-Plotly-blueviolet)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

---

## Overview

This project is an end-to-end **GitHub analytics system** that analyzes repository data to uncover trends, growth patterns, and ecosystem insights.

Unlike traditional analytics projects, this system focuses on **growth intelligence**, identifying not just popular repositories but also **fastest-growing technologies and trends**.

---
## Live Dashboard

Experience the interactive dashboard in real time: [Dashboard Link](https://git-developer-analytics.streamlit.app)

--- 
## 📸 Dashboard Preview

![Dashboard](images/dashboard.png)

---

## Key Questions Answered

* Which programming languages dominate GitHub?
* Which repositories are growing the fastest?
* What factors contribute to repository popularity?
* How does repository age affect growth and stars?
* Which technologies are currently trending?

---

## Unique Features

* **Stars per Year (Growth Metric)** → identifies trending repositories
* **Growth vs Popularity Analysis** → deeper insights beyond raw metrics
* **Language-based filtering**
* **Interactive dashboard with real-time insights**

---

## Tech Stack

* **Python** (Pandas, Requests)
* **GitHub REST API**
* **SQLite (SQL Analysis)**
* **Plotly** (visualization)
* **Streamlit** (dashboard)

---

## Project Structure

```id="o0r1lf"
github-developer-analytics/

data/
  raw/
  processed/

notebooks/
  data_collection.ipynb
  data_cleaning.ipynb
  analysis.ipynb

sql/
  analysis_queries.sql

dashboard/
  app.py

images/
  dashboard.png

README.md
requirements.txt
```

---

## How to Run the Project

### 1. Clone the repository

```id="mx7v3b"
git clone https://github.com/siddhantchasta/github-developer-analytics.git
cd github-developer-analytics
```

### 2. Install dependencies

```id="i3oygh"
pip install -r requirements.txt
```

### 3. Run the dashboard

```id="5a6x2x"
streamlit run dashboard/app.py
```

---

## Data Pipeline

```id="4p9n7j"
GitHub API → Data Collection → Data Cleaning → Feature Engineering → SQL Analysis → Dashboard
```

---

## Key Insights

* Python and JavaScript dominate the open-source ecosystem
* AI/LLM-related repositories (AutoGPT, DeepSeek, etc.) show extremely high growth
* New repositories grow rapidly but stabilize over time
* Growth metrics provide better insight than raw star counts

---

## What I Learned

* Working with real-world APIs and JSON data
* Designing meaningful features (stars_per_year)
* Performing advanced SQL-based analysis
* Building interactive dashboards for data storytelling

---

## Why This Project Stands Out

* Goes beyond basic EDA → focuses on **trend detection**
* Combines **API + Data Engineering + Analytics + Dashboard**
* Uses **custom growth metrics**, not just standard analysis
* Demonstrates **real-world data pipeline thinking**

---

## Future Improvements

* Add real-time GitHub API streaming
* Deploy dashboard online
* Add ML model for trend prediction
* Build recommendation system for trending repos

---

## Author

Siddhant Chasta
IIT Kharagpur

---

⭐ If you found this project useful, consider giving it a star!
