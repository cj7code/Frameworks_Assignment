# 📊 Frameworks Assignment – CORD-19 Data Explorer

## 📖 Overview
This project is part of the **Python Frameworks Assignment**. It explores the **CORD-19 metadata dataset**, focusing on COVID-19 research papers. The project demonstrates a beginner-friendly data science workflow:

1. **Data Loading & Exploration** – using pandas to inspect the dataset.  
2. **Data Cleaning & Preparation** – handling missing values, converting dates, and creating helper features.  
3. **Analysis & Visualization** – generating counts, charts, and a word cloud.  
4. **Streamlit App** – building a simple interactive app to explore findings.  
5. **Reflection & Documentation** – summarizing insights and challenges.  

---

## 🎯 Learning Objectives
By completing this project, you will:
- Practice loading and exploring a real-world dataset.  
- Learn basic **data cleaning** techniques.  
- Create meaningful **visualizations** with Matplotlib/Seaborn.  
- Build an **interactive Streamlit application**.  
- Present findings in a simple and accessible way.  

---

## 📂 Project Structure
Frameworks_Assignment/
│── analysis.ipynb # Jupyter Notebook
│
│── app.py # Streamlit app
│
│── metadata_clean_sample.csv # Sample CSV
│
│── plots/
│     ├── publications_by_year.png
│     ├── top_journals.png
│     ├── title_wordcloud.png
│     └── source_distribution.png
│
│── README.md
│── requirements.txt

yaml
Copy code

---

## ⚙️ Installation & Setup
### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/Frameworks_Assignment.git
cd Frameworks_Assignment
2. Create a virtual environment (recommended)
bash
Copy code
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
3. Install dependencies
bash
Copy code
pip install -r requirements.txt
requirements.txt contains:

nginx
Copy code
pandas
matplotlib
seaborn
streamlit
wordcloud
nltk
🚀 Usage
1. Run the Jupyter Notebook
bash
Copy code
jupyter notebook analysis.ipynb
Explore data, clean it, and generate visualizations using the 40,000-row sample.

2. Run the Streamlit App
bash
Copy code
streamlit run app.py
Open a browser window to interactively explore:

Year slider

Journal and source filters

Interactive charts

Word cloud of paper titles

📊 Findings from the 40,000-Row Sample
1. Papers by Year
Low research output before 2019.

Spike in 2020–2021, reflecting the COVID-19 research surge.

Publications decline in 2022, but remain higher than pre-pandemic levels.

Example chart:

2. Top Journals
Most frequent publishers in the sample:

BMJ

PLOS ONE

Nature

The Lancet

Journal of Virology

Example chart:

3. Frequent Words in Titles
Common words highlight research focus:

COVID-19, SARS-CoV-2, pandemic, coronavirus, infection, patients, health

Example Word Cloud:

4. Sources of Papers
Major sources: PMC, medRxiv, bioRxiv.

Open-access repositories were key for rapid dissemination.

Example chart:

✅ Reflection
Using a 40,000-row sample made analysis faster and allowed GitHub hosting.

Trends mirror the full dataset: rapid research response in 2020, leading journals and repositories dominated publications.

Exact counts differ from the full dataset, but overall insights are preserved.

🧹 Handling Missing Data
Missing journal → replaced with "Unknown".

Missing publish_time → dropped when year is required.

Other missing text (title, abstract) → replaced with empty string.

📬 Submission
GitHub Repository: Frameworks_Assignment

Contains: Notebook, Streamlit app, cleaned sample CSV, plots, README, and requirements.

⚠️ Notes
The full dataset (~900MB) is not included due to GitHub limits.

The 40,000-row sample CSV (metadata_clean_sample.csv) is used for demonstration.

To run the full pipeline, download metadata.csv from Kaggle.

---
2025