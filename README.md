# CORD-19 Data Analysis and Streamlit App

## Overview

This project explores the CORD-19 research dataset, focusing on COVID-19 research papers. The goal was to practice basic data analysis, visualization, and building an interactive web application using Streamlit.

---

## What I Did

1. **Data Loading**
   - Loaded `metadata.csv` from the CORD-19 dataset using pandas.
   - Examined the dataset structure, dimensions, and missing values.

2. **Data Cleaning**
   - Handled missing data by dropping or filtering incomplete rows in key columns.
   - Converted `publish_time` to datetime format and extracted the publication year.
   - Created `metadata_clean.csv` for analysis.

3. **Data Analysis & Visualization**
   - Counted papers by publication year.
   - Identified top journals publishing COVID-19 research.
   - Generated a word cloud from paper titles.
   - Created visualizations:
     - Publications per year (bar chart)
     - Top 10 journals (bar chart)
     - Word cloud of paper titles

4. **Streamlit App**
   - Built an interactive web app to explore the data.
   - Added a slider for year filtering.
   - Displayed all visualizations dynamically based on selected year range.
   - Showed a sample table of papers.

---

## Challenges Faced

- **Python environment issues**: Initially had problems with missing modules (`pandas`, `streamlit`) and running the virtual environment in VS Code.
- **Missing data**: Many columns had missing values; decided to focus analysis on columns with enough data (e.g., title, journal, publish_time).
- **Streamlit path issues**: Needed to install Streamlit inside the venv and activate it correctly to run the app.

---

## Insights

- Most COVID-19 papers were published in **2020 and 2021**.
- Top journals publishing COVID-19 research included prominent medical and scientific journals (e.g., *The Lancet*, *Nature*, etc.).
- The most frequent words in paper titles highlight common research topics like "COVID", "SARS-CoV-2", and "vaccine".

---

## Usage

1. Activate the virtual environment:

```powershell
.\.venv\Scripts\activate.bat
