# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
import os

st.set_page_config(page_title="CORD-19 Data Explorer", layout="wide")

st.title("CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research papers")

# -------------------------------
# 1. Load cleaned dataset
# -------------------------------
csv_path = "metadata_clean.csv"
if not os.path.exists(csv_path):
    st.error(f"File not found: {csv_path}. Run analysis.py first!")
    st.stop()

df = pd.read_csv(csv_path)

# -------------------------------
# 2. Sidebar filters
# -------------------------------
years = df['year'].dropna().unique()
years.sort()
year_range = st.sidebar.slider("Select year range", int(min(years)), int(max(years)), (int(min(years)), int(max(years))))

top_n = st.sidebar.slider("Top N journals to show", 5, 20, 10)

df_filtered = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

st.write(f"Showing papers from {year_range[0]} to {year_range[1]}")
st.write(f"Total papers: {df_filtered.shape[0]}")

# -------------------------------
# 3. Publications by year
# -------------------------------
st.subheader("Publications by Year")
year_counts = df_filtered['year'].value_counts().sort_index()

fig1, ax1 = plt.subplots(figsize=(10,5))
sns.barplot(x=year_counts.index, y=year_counts.values, palette="viridis", ax=ax1)
ax1.set_xlabel("Year")
ax1.set_ylabel("Number of Papers")
st.pyplot(fig1)

# -------------------------------
# 4. Top Journals
# -------------------------------
st.subheader(f"Top {top_n} Journals")
top_journals = df_filtered['journal'].value_counts().head(top_n)

fig2, ax2 = plt.subplots(figsize=(10,5))
sns.barplot(y=top_journals.index, x=top_journals.values, palette="magma", ax=ax2)
ax2.set_xlabel("Number of Papers")
ax2.set_ylabel("Journal")
st.pyplot(fig2)

# -------------------------------
# 5. Word Cloud for Paper Titles
# -------------------------------
st.subheader("Word Cloud of Paper Titles")
titles_text = " ".join(df_filtered['title'].dropna().astype(str))
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(titles_text)

fig3, ax3 = plt.subplots(figsize=(15,7))
ax3.imshow(wordcloud, interpolation='bilinear')
ax3.axis("off")
st.pyplot(fig3)

# -------------------------------
# 6. Show sample data
# -------------------------------
st.subheader("Sample Data")
st.dataframe(df_filtered.head(20))
