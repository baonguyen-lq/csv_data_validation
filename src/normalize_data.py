import os

import pandas as pd
import csv

# Output path
output_dir = "data/normalized"
output_path = os.path.join(output_dir, "clean.csv")

df = pd.read_csv('data/raw/tmdb-movies.csv')
print("Pandas shape (rows, columns):", df.shape)

with open('data/raw/tmdb-movies.csv', 'r') as f:
    reader = csv.reader(f)
    header = next(reader)
    column_counts = {}
    for row in reader:
        count = len(row)
        column_counts[count] = column_counts.get(count, 0) + 1

print("Row column counts:", column_counts)

# Create directory if it doesn't exist
os.makedirs(output_dir, exist_ok=True)
df.to_csv('data/normalized/clean.csv', index=False)