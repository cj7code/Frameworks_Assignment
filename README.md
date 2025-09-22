# 📊 Frameworks Assignment – CORD-19 Data Explorer

## Overview
This project explores the CORD-19 metadata dataset (~40k sample) focusing on COVID-19 research papers. It demonstrates basic Python data analysis, visualization, and a Streamlit interactive app.

## 📁 Project Structure
```
Frameworks_Assignment/
├── analysis.ipynb # Jupyter Notebook analysis
├── app.py # Streamlit web application
├── metadata_clean_sample.csv # Sample dataset (40k rows)
├── plots/ # Generated visualizations
│      ├── publications_by_year.png
│      ├── top_journals.png
│      ├── title_wordcloud.png
│      └── source_distribution.png
├── README.md
└── requirements.txt
```

## ⚡ Quick Start

### 1. Clone & Setup
```bash
git clone https://github.com/cj7code/Frameworks_Assignment.git
cd Frameworks_Assignment
```
2. Create Virtual Environment
```bash
# Mac/Linux
python -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```
3. Install Dependencies
```bash
pip install -r requirements.txt
```
🚀 Usage
Run Jupyter Notebook
```bash
jupyter notebook analysis.ipynb
```
Launch Streamlit App
```bash
streamlit run app/app.py
```
# 📊 Key Findings (40,000-Row Sample)
## 1. Publications Timeline
2020–2021: Significant research output spike due to COVID-19

2022: Decline but remains higher than pre-pandemic levels

## 2. Top Journals
BMJ, PLOS ONE, Nature, The Lancet, Journal of Virology

## 3. Common Title Keywords
COVID-19, SARS-CoV-2, pandemic, coronavirus, infection, patients

## 4. Primary Data Sources
PMC, medRxiv, bioRxiv

# 🛠️ Data Cleaning
* Missing Value Handling
* Missing journal: Replaced with "Unknown
* Missing publish_time: Dropped when year analysis required
* Missing title/abstract: Replaced with empty string

# 💡 Technical Notes
File Size Considerations
Sample dataset: 40k rows (manageable for GitHub)

Full dataset: ~900 MB (excluded due to GitHub size limits)

## Dependencies
### Core packages include:

* pandas, numpy (data manipulation)

* matplotlib, seaborn (visualization)

* streamlit (web app)

* wordcloud (text analysis)

## 🔍 Analysis Features
* Exploratory Analysis
* Temporal trends in publications

* Journal distribution analysis

* Title keyword frequency

* Data source contributions

## Interactive Components
* Streamlit dashboard for dynamic exploration

* Filtering capabilities by year/journal/source

* Visualizations of key metrics

## 📈 Sample Output

### Publication Trends Over Time
![Publications by Year](plots/publications_by_year.png)

### Top Journals Analysis
![Top Journals](plots/top_journals.png)

### Title Word Cloud
![Word Cloud](plots/title_wordcloud.png)

### Data Source Distribution
![Source Distribution](plots/source_distribution.png)

Note: This project uses a representative sample of the full CORD-19 dataset for demonstration purposes while maintaining GitHub repository size limits.