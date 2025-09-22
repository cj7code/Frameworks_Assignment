# app.py
# Simple Streamlit app to explore metadata_clean.csv
# File in the same folder as metadata_clean.csv

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
from wordcloud import WordCloud
import nltk
import string

# Ensure NLTK stopwords are available
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')
from nltk.corpus import stopwords

st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")

st.title("CORD-19 Data Explorer (using metadata_clean.csv)")
st.markdown(
    "Simple interactive explorer. Use the controls in the sidebar to filter the dataset."
)

CSV_PATH = "metadata_clean_sample.csv"   # file must be in same folder as app.py

# ---------------------
# Data loading with caching (speeds up repeated runs in streamlit)
# ---------------------
@st.cache_data  # caches returned DataFrame across reruns (Streamlit >= v1.18)
def load_data(path):
    # parse dates if present and reduce memory usage where possible
    try:
        df = pd.read_csv(path, low_memory=False, parse_dates=['publish_time'])
    except Exception:
        # fallback if publish_time not present or parse fails
        df = pd.read_csv(path, low_memory=False)
    # Ensure expected columns exist
    if 'year' not in df.columns:
        if 'publish_time' in df.columns:
            df['year'] = pd.to_datetime(df['publish_time'], errors='coerce').dt.year
        else:
            df['year'] = pd.NA
    # Fill missing journal with 'Unknown' (recommended)
    if 'journal' in df.columns:
        df['journal'] = df['journal'].fillna('Unknown')
    else:
        df['journal'] = 'Unknown'
    # Ensure source exists
    if 'source' not in df.columns and 'source_x' in df.columns:
        df['source'] = df['source_x'].fillna('Unknown')
    elif 'source' not in df.columns:
        df['source'] = 'Unknown'
    # Some helpful text fields
    for col in ['title', 'abstract']:
        if col not in df.columns:
            df[col] = ''
    # Word counts (fast features)
    df['title_word_count'] = df['title'].fillna('').astype(str).apply(lambda s: len(s.split()))
    df['abstract_word_count'] = df['abstract'].fillna('').astype(str).apply(lambda s: len(s.split()))
    return df

df = load_data(CSV_PATH)

# ---------------------
# Sidebar controls
# ---------------------
st.sidebar.header("Filters")

# Year range slider
years = df['year'].dropna().unique()
if len(years) > 0:
    min_year = int(df['year'].min())
    max_year = int(df['year'].max())
else:
    min_year, max_year = 2019, 2022
year_range = st.sidebar.slider("Select year range", min_year, max_year, (min_year, max_year))

# Journal selection (top 50)
top_journals = df['journal'].value_counts().head(50).index.tolist()
selected_journal = st.sidebar.selectbox("Journal (top 50)", options=["All"] + top_journals)

# Source multiselect (top 20)
top_sources = df['source'].value_counts().head(20).index.tolist()
selected_sources = st.sidebar.multiselect("Sources (top 20)", options=["All"] + top_sources, default=["All"])

show_wordcloud = st.sidebar.checkbox("Show title word cloud", value=True)

# ---------------------
# Filtering data
# ---------------------
filtered = df.copy()
filtered = filtered[(filtered['year'] >= year_range[0]) & (filtered['year'] <= year_range[1])]

if selected_journal != "All":
    filtered = filtered[filtered['journal'] == selected_journal]

if "All" not in selected_sources:
    filtered = filtered[filtered['source'].isin(selected_sources)]

# ---------------------
# Main Page: metrics and plots
# ---------------------
st.subheader("Summary")
col1, col2, col3 = st.columns(3)
col1.metric("Papers (rows)", len(filtered))
col2.metric("Unique journals", int(filtered['journal'].nunique()))
col3.metric("Avg abstract words", float(filtered['abstract_word_count'].mean()) if len(filtered) > 0 else 0)

# Publications over time
st.subheader("Publications by year")
year_counts = filtered['year'].value_counts().sort_index()
fig1, ax1 = plt.subplots(figsize=(8, 3.5))
if len(year_counts) > 0:
    ax1.bar(year_counts.index.astype(int), year_counts.values)
ax1.set_xlabel("Year")
ax1.set_ylabel("Number of papers")
st.pyplot(fig1)

# Top journals
st.subheader("Top journals (subset)")
top = filtered['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots(figsize=(8, 3.5))
top[::-1].plot(kind='barh', ax=ax2)
ax2.set_xlabel("Number of papers")
st.pyplot(fig2)

# Source distribution
st.subheader("Top sources")
top_s = filtered['source'].value_counts().head(10)
fig3, ax3 = plt.subplots(figsize=(8, 3.5))
top_s.plot(kind='bar', ax=ax3)
ax3.set_ylabel("Number of papers")
st.pyplot(fig3)

# Word cloud (titles)
if show_wordcloud:
    st.subheader("Word cloud: Titles")
    # Build a simple stopword set
    stop_words = set(stopwords.words('english'))
    extra = {"covid", "covid-19", "sars-cov-2", "coronavirus", "study", "analysis", "results"}
    stop_words = stop_words.union(extra)
    text = " ".join(filtered['title'].dropna().astype(str).tolist()).lower()
    # Remove punctuation for cleaner words
    text = text.translate(str.maketrans('', '', string.punctuation))
    if text.strip() == "":
        st.write("No title text available for word cloud.")
    else:
        wc = WordCloud(width=800, height=400, stopwords=stop_words, background_color="white", max_words=150)
        wc.generate(text)
        fig_wc, ax_wc = plt.subplots(figsize=(10, 4))
        ax_wc.imshow(wc, interpolation="bilinear")
        ax_wc.axis("off")
        st.pyplot(fig_wc)

# Show data sample and download filtered subset
st.subheader("Sample of data (filtered)")
st.dataframe(filtered[['title', 'journal', 'source', 'year']].head(200))

# Optional: let user download the filtered subset
csv_bytes = filtered.to_csv(index=False).encode('utf-8')
st.download_button("Download filtered CSV", data=csv_bytes, file_name="filtered_metadata.csv", mime="text/csv")

st.markdown("---")
st.markdown("Notes: if your CSV is large, consider reducing size before upload or using a sampled version.")
