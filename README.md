# 🏏 PitchPrice — IPL Dynamic Ticket Pricing Engine

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-1.x-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-EDA-11557C?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

> **A data-driven dynamic pricing system for IPL cricket matches** — analyzing demand signals, rivalry intensity, venue tiers, star power, and seasonal patterns to recommend optimal ticket price bands.

---

## 📌 Table of Contents

- [Project Overview](#-project-overview)
- [Business Problem](#-business-problem)
- [Dataset](#-dataset)
- [Project Structure](#-project-structure)
- [Exploratory Data Analysis](#-exploratory-data-analysis)
- [Key Insights](#-key-insights)
- [Tech Stack](#-tech-stack)
- [How to Run](#-how-to-run)
- [Results & Visualizations](#-results--visualizations)
- [Future Roadmap](#-future-roadmap)
- [Author](#-author)

---

## 🔍 Project Overview

PitchPrice is an **end-to-end exploratory data analysis (EDA) and feature engineering project** built on 10+ years of IPL match data. It reverse-engineers the factors that drive ticket demand and maps them to five pricing tiers — **General, Bronze, Silver, Gold, and Platinum** — to simulate a real-world dynamic pricing engine similar to those used by Ticketmaster or BookMyShow.

This project demonstrates practical skills in:
- Large-scale sports data wrangling
- Multi-source dataset merging and feature construction
- Demand scoring and price band classification
- Rich visual storytelling with Matplotlib

---

## 💼 Business Problem

> *"IPL franchises and venue operators leave significant revenue on the table by using flat ticket pricing, regardless of match importance, rivalry intensity, or star player availability."*

**Goal:** Build a feature-rich dataset and demand scoring model that can power a dynamic pricing recommendation system — adjusting prices in real time based on match-level signals.

---

## 📂 Dataset

This project uses a custom-engineered dataset built from **6 raw CSV sources**:

| File | Description |
|------|-------------|
| `01_master_matches.csv` | Core IPL match records (2008–present) |
| `02_kaggle_matches_clean.csv` | Cleaned Kaggle IPL dataset |
| `03_cricsheet_matches.csv` | Ball-by-ball match metadata |
| `05_match_aggregated_stats.csv` | Team performance aggregates |
| `06_team_home_away_stats.csv` | Home/away win rates per team |
| `07_top_batsmen.csv` | Star player index source |
| `08_players_profile.csv` | Player profiles and ratings |
| `09_teams.csv` | Franchise metadata |
| **`10_pitchprice_features.csv`** | ✅ **Final engineered feature dataset** |

### Key Features in Final Dataset

| Feature | Description |
|---------|-------------|
| `demand_score` | Composite demand index (0–100) |
| `rivalry_score` | Historical rivalry intensity between two teams |
| `match_importance` | Season-stage weight (Early → Finals) |
| `star_power_index` | Combined star rating of playing XI |
| `entertainment_score` | Historic match excitement rating |
| `venue_tier` | Tier-3 / Tier-2 / Tier-1 / Tier-1 Mega |
| `price_band` | Target label: General / Bronze / Silver / Gold / Platinum |
| `is_weekend` | Boolean weekend flag |
| `season` | IPL season year |
| `month` | Calendar month of match |

---

## 📁 Project Structure

```
pitchprice-ipl/
│
├── data/
│   ├── 01_master_matches.csv
│   ├── 02_kaggle_matches_clean.csv
│   ├── 03_cricsheet_matches.csv
│   ├── 05_match_aggregated_stats.csv
│   ├── 06_team_home_away_stats.csv
│   ├── 07_top_batsmen.csv
│   ├── 08_players_profile.csv
│   ├── 09_teams.csv
│   └── 10_pitchprice_features.csv       ← Final feature dataset
│
├── outputs/
│   ├── plot1_price_band.png
│   ├── plot2_demand_distribution.png
│   ├── plot3_venue_tier_demand.png
│   ├── plot4_demand_by_season.png
│   ├── plot5_weekend_weekday_demand.png
│   ├── plot6_top_rivalries.png
│   ├── plot7_star_power.png
│   ├── plot8_match_importance.png
│   ├── plot9_demand_by_month.png
│   └── plot10_heatmap.png
│
├── main.py                               ← EDA + visualization script
├── requirements.txt
└── README.md
```

---

## 📊 Exploratory Data Analysis

Ten visualizations were produced to understand demand patterns across different dimensions:

| # | Plot | Insight |
|---|------|---------|
| 1 | Price Band Distribution (Donut) | Class balance across 5 pricing tiers |
| 2 | Demand Score Distribution (Histogram) | Shape and spread of demand |
| 3 | Avg Demand by Venue Tier (Bar) | Tier-1 Mega venues drive highest demand |
| 4 | Demand by Season (Line) | Year-over-year trends and anomalies |
| 5 | Weekend vs Weekday Demand (Bar) | Weekend premium quantification |
| 6 | Top Rivalries by Demand (Bar) | Most commercially attractive fixtures |
| 7 | Star Power vs Demand (Scatter) | Pearson correlation of star index |
| 8 | Match Importance vs Demand (Boxplot) | Finals vs early-stage demand gap |
| 9 | Demand by Month (Bar) | Seasonal calendar effects |
| 10 | Price Band × Venue Tier (Heatmap) | Cross-tab pricing concentration |

---

## 💡 Key Insights

- 📅 **Weekend matches** command a measurable demand premium over weekdays
- 🏟️ **Tier-1 Mega venues** (Wankhede, Eden Gardens) show significantly higher average demand scores
- ⭐ **Star Power Index** has a positive Pearson correlation with demand score
- 🏆 **Finals and Pre-Playoff** matches exhibit the widest demand distribution — highest upside AND variance
- 🔥 **Rivalry fixtures** (CSK vs MI, RCB vs KKR) consistently outperform non-rivalry matches
- 📈 Demand peaks in **April–May** aligning with the playoff push phase of the tournament

---

## 🛠 Tech Stack

- **Python 3.10+**
- **Pandas** — data wrangling and aggregation
- **NumPy** — numerical operations and correlation
- **Matplotlib** — all 10 custom dark-themed visualizations
- **VS Code** — development environment

---

## ▶️ How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/pitchprice-ipl.git
cd pitchprice-ipl
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the EDA script
```bash
python main.py
```

All 10 plots will be saved to the `outputs/` folder automatically.

---

## 📦 requirements.txt

```
pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
```

---

## 🗺️ Future Roadmap

- [ ] **ML Model** — Train a classifier (Random Forest / XGBoost) to predict `price_band`
- [ ] **Real-time API** — Flask/FastAPI endpoint that accepts match metadata and returns a recommended price band
- [ ] **Interactive Dashboard** — Streamlit or Power BI dashboard for franchise use
- [ ] **Live Data Integration** — Connect to CricInfo or ESPNcricinfo API for real-time squad data
- [ ] **Revenue Simulation** — Model revenue uplift from dynamic vs flat pricing

---

## 👤 Author

**[Your Name]**
- 🔗 LinkedIn: [linkedin.com/in/yourprofile](https://linkedin.com/in/yourprofile)
- 💻 GitHub: [github.com/yourusername](https://github.com/yourusername)
- 📧 Email: your.email@example.com

---

## ⭐ If you found this project useful, please give it a star!

> *Built with passion for cricket, data, and clean code.*
