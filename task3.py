import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter

# Read the Netflix dataset
df = pd.read_csv("C:/Users/gulna/Downloads/csv1/netflix_titles.csv")

# Show the first 5 rows
print(df.head())

# Display basic info
print(df.info())

# ===================== 1. Content count by release year =====================
year_counts = df['release_year'].value_counts().sort_index()

plt.figure(figsize=(12, 6))
sns.barplot(x=year_counts.index, y=year_counts.values, color='salmon')
plt.title("Number of Contents by Release Year")
plt.xlabel("Year")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ===================== 2. Top 10 most common genres =====================
all_genres = []
for genres in df['listed_in'].dropna():
    all_genres.extend([genre.strip() for genre in genres.split(',')])

genre_counts = Counter(all_genres)
top_genres = dict(genre_counts.most_common(10))

plt.figure(figsize=(10, 6))
sns.barplot(x=list(top_genres.values()), y=list(top_genres.keys()), palette="viridis")
plt.title("Top 10 Genres")
plt.xlabel("Count")
plt.ylabel("Genre")
plt.tight_layout()
plt.show()

# ===================== 3. Movie vs TV Show (Pie Chart) =====================
type_counts = df['type'].value_counts()

plt.figure(figsize=(6, 6))
plt.pie(type_counts, labels=type_counts.index, autopct='%1.1f%%', startangle=140, colors=['skyblue', 'lightgreen'])
plt.title("Distribution of Movies and TV Shows")
plt.axis('equal')
plt.show()

# ===================== 4. Content added per year (Line Chart) =====================
# Extract year from 'date_added' column
df['date_added'] = df['date_added'].dropna()
year_added = df['date_added'].dropna().apply(lambda x: x.strip().split()[-1])
year_added = year_added.value_counts().sort_index()

plt.figure(figsize=(10, 5))
sns.lineplot(x=year_added.index, y=year_added.values, marker='o', color='coral')
plt.title("Content Added to Netflix by Year")
plt.xlabel("Year Added")
plt.ylabel("Number of Titles")
plt.grid(True)
plt.tight_layout()
plt.show()

# ===================== 5. Simple dashboard (3 charts in 1 figure) =====================
plt.figure(figsize=(15, 5))

# Subplot 1: Pie chart
plt.subplot(1, 3, 1)
plt.pie(type_counts, labels=type_counts.index, autopct='%1.1f%%', startangle=90)
plt.title("Content Type Distribution")

# Subplot 2: Barplot of genres
plt.subplot(1, 3, 2)
sns.barplot(x=list(top_genres.values()), y=list(top_genres.keys()), palette="mako")
plt.title("Top 10 Genres")

# Subplot 3: Line chart of content release over years
plt.subplot(1, 3, 3)
sns.lineplot(x=year_counts.index, y=year_counts.values, color='purple')
plt.title("Content Count by Release Year")

plt.tight_layout()
plt.show()


