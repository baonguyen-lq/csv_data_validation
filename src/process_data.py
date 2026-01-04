import pandas as pd

# Load the clean data (use the properly parsed one)
df = pd.read_csv('data/normalized/clean.csv')

# Prepare summary lines
summary_lines = ["TMDB MOVIES DATA ANALYSIS RESULTS", "=" * 50, ""]

# Task 1: Sort by release date descending → save CSV
df['release_date'] = pd.to_datetime(df['release_date'], format='%m/%d/%y', errors='coerce')
df_sorted = df.sort_values('release_date', ascending=False)
df_sorted.to_csv('result/task1_sorted_release_desc.csv', index=False)
summary_lines.append("Task 1: Movies sorted by release date (newest first)")
summary_lines.append("   → Saved to: task1_sorted_release_desc.csv")
summary_lines.append("")

# Task 2: Filter vote_average > 7.5 → save CSV
df['vote_average'] = pd.to_numeric(df['vote_average'], errors='coerce')
high_rated = df[df['vote_average'] > 7.5]
high_rated.to_csv('result/task2_high_rated.csv', index=False)
summary_lines.append("Task 2: Movies with average vote > 7.5")
summary_lines.append(f"   → Total movies: {len(high_rated)}")
summary_lines.append("   → Saved to: task2_high_rated.csv")
summary_lines.append("")

# Task 3: Highest and lowest revenue
max_rev = df.loc[df['revenue'].idxmax()]
min_rev = df.loc[df['revenue'].idxmin()]

summary_lines.append("Task 3: Highest and lowest revenue movies")
summary_lines.append(f"   Highest revenue:")
summary_lines.append(f"      Title : {max_rev['original_title']} ({max_rev['release_year']})")
summary_lines.append(f"      Revenue: ${max_rev['revenue']:,.0f}")
summary_lines.append(f"   Lowest revenue:")
summary_lines.append(f"      Title : {min_rev['original_title']} ({min_rev['release_year']})")
summary_lines.append(f"      Revenue: ${min_rev['revenue']:,.0f}")
summary_lines.append("")

# Task 4: Total revenue
total_revenue = df['revenue'].sum()
summary_lines.append("Task 4: Total revenue of all movies")
summary_lines.append(f"   Total revenue: ${total_revenue:,.0f}")
summary_lines.append("")

# Task 5: Top 10 most profitable movies → save CSV
df['profit'] = df['revenue'] - df['budget']
top10_profit = df.nlargest(10, 'profit')[['original_title', 'profit', 'revenue', 'budget', 'release_year']]
top10_profit.to_csv('result/task5_top10_profit.csv', index=False)

summary_lines.append("Task 5: Top 10 movies by profit")
summary_lines.append("   → Saved detailed list to: task5_top10_profit.csv")
summary_lines.append("   Preview (Top 5):")
for i, row in top10_profit.head(5).iterrows():
    summary_lines.append(f"      {i+1}. {row['original_title']} ({row['release_year']}) — Profit: ${row['profit']:,.0f}")
summary_lines.append("")

# Task 6: Director and actor with most movies
director_counts = df['director'].value_counts()
top_director = director_counts.idxmax()
top_director_count = director_counts.max()

# Explode cast (pipe-separated)
actor_counts = df['cast'].str.split('|', expand=True).stack().str.strip().value_counts()
top_actor = actor_counts.idxmax()
top_actor_count = actor_counts.max()

summary_lines.append("Task 6: Director and actor with most appearances")
summary_lines.append(f"   Director with most movies: {top_director} ({top_director_count} movies)")
summary_lines.append(f"   Actor with most movies   : {top_actor} ({top_actor_count} movies)")
summary_lines.append("")

# Task 7: Genre statistics → save CSV + print top
genre_counts = df['genres'].str.split('|', expand=True).stack().str.strip().value_counts()
genre_counts.to_csv('result/task7_genre_counts.csv', header=['movie_count'])

summary_lines.append("Task 7: Number of movies by genre")
summary_lines.append("   → Full list saved to: task7_genre_counts.csv")
summary_lines.append("   Top 10 genres:")
for genre, count in genre_counts.head(10).items():
    summary_lines.append(f"      {genre:<20} : {count} movies")
summary_lines.append("")

# Write everything to results_summary.txt
with open('result/results_summary.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(summary_lines))

print("All tasks completed!")
print("→ CSV files saved:")
print("   task1_sorted_release_desc.csv")
print("   task2_high_rated.csv")
print("   task5_top10_profit.csv")
print("   task7_genre_counts.csv")
print("\n→ All text results written to: results_summary.txt")