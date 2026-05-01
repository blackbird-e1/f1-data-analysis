# 🏎️ Formula 1 Data Analysis Project

## 📌 Overview

This project performs **Exploratory Data Analysis (EDA)** on Formula 1 race data using Python.
It focuses on understanding driver performance, constructor dominance, race trends, and relationships between starting positions and final outcomes.

The analysis involves:

* Data cleaning and preprocessing
* Merging multiple datasets
* Handling missing values
* Visualizing insights using plots

---

## 📂 Dataset

The project uses multiple CSV files:

* `results.csv`
* `races.csv`
* `drivers.csv`
* `constructors.csv`

These datasets are merged to create a unified dataset for analysis.

---

## ⚙️ Features & Analysis

### 🔹 Data Preprocessing

* Merged multiple datasets using common keys
* Removed unnecessary columns
* Renamed columns for clarity
* Handled missing values (`\\N → NaN`)
* Converted data types for analysis

### 🔹 Exploratory Data Analysis

#### 🥇 Top Drivers by Wins

* Identified drivers with the most Grand Prix wins
* Visualized top 10 drivers

#### 🏆 Top Constructors

* Analyzed constructors with the highest number of wins
* Compared top teams in F1 history

#### 📉 Grid vs Finishing Position

* Explored correlation between starting grid and finishing position
* Used regression plot for trend analysis

#### 🚀 Speed Analysis

* Studied average fastest lap speeds across circuits
* Compared trends across years (2004 onwards)

---

## 📊 Visualizations

The project uses:

* **Matplotlib**
* **Seaborn**

Key plots include:

* Bar charts (Drivers & Constructors)
* Regression plots (Grid vs Finish)
* FacetGrid (Speed trends across GPs)

---

## 🛠️ Tech Stack

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn

---

## 🚀 How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/f1-data-analysis.git
cd f1-data-analysis
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the script:

```bash
python main.py
```

---

## 📈 Key Insights

* Certain drivers dominate across multiple seasons
* Strong correlation between starting position and finishing rank
* Constructor performance varies significantly across eras
* Average lap speeds have increased over time due to technological advancements

---

## 📌 Future Improvements

* Add interactive dashboards (Plotly / Streamlit)
* Perform predictive modeling
* Include race strategy analysis

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork the repo and submit a pull request.
