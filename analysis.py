# analysis.py
import os
import sys

# ----------- Ensure we're using the correct Python interpreter -----------
print("Python executable:", sys.executable)
print("Current working directory:", os.getcwd())

# -------------------------------
# 1. Import packages
# -------------------------------
try:
    import pandas as pd
    import matplotlib.pyplot as plt
    import seaborn as sns
    from wordcloud import WordCloud
except ImportError as e:
    print("❌ Missing package:", e.name)
    print("Run 'pip install pandas matplotlib seaborn wordcloud' in your terminal")
    sys.exit(1)

# -------------------------------
# 2. Load raw dataset
# -------------------------------
csv_path = "metadata.csv"
if not os.path.exists(csv_path):
    print(f"❌ File not found: {csv_path}")
    sys.exit(1)

df = pd.read_csv(csv_path)
print("✅ Dataset loaded!")
print("Shape:", df.shape)

# -------------------------------
# 3. Clean data
# -------------------------------
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year
df_clean = df.dropna(subset=['title', 'publish_time'])
print("✅ After cleaning:", df_clean.shape)

# Save cleaned dataset
df_clean.to_csv("metadata_clean.csv", index=False)
print("✅ Saved cleaned dataset as metadata_clean.csv")

# -------------------------------
# 4. Publications per year
# -------------------------------
year_counts = df_clean['year'].value_counts().sort_index()
plt.figure(figsize=(10,5))
sns.barplot(x=year_counts.index, y=year_counts.values, palette="viridis")
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("publications_by_year.png")
plt.show()
print("📊 Saved publications_by_year.png")

# -------------------------------
# 5. Top 10 journals
# -------------------------------
top_journals = df_clean['journal'].value_counts().head(10)
plt.figure(figsize=(10,5))
sns.barplot(y=top_journals.index, x=top_journals.values, palette="magma")
plt.title("Top 10 Journals")
plt.xlabel("Number of Papers")
plt.ylabel("Journal")
plt.tight_layout()
plt.savefig("top_journals.png")
plt.show()
print("📊 Saved top_journals.png")

# -------------------------------
# 6. Word cloud for paper titles
# -------------------------------
titles_text = " ".join(df_clean['title'].dropna().astype(str))
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(titles_text)

plt.figure(figsize=(15,7))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis("off")
plt.tight_layout()
plt.savefig("titles_wordcloud.png")
plt.show()
print("📊 Saved titles_wordcloud.png")

print("✅ All done!")
