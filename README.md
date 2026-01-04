# csv_data_validation

## Table of Contents
- [Introduction](#introduction)
- [Requirements (tasks)](#requirements-tasks)
- [Key Insights Generated](#key-insights-generated)
- [Key features and Learnings](#key-features-and-learnings)
- [File Structure](#file-structure)
- [Installation & Usage](#installation--usage)
---
## Introduction
A data engineering project using the TMDB **10866** Movies dataset from link
[https://raw.githubusercontent.com/yinghaoz1/tmdb-movie-dataset-analysis/master/tmdb-movies.csv](https://raw.githubusercontent.com/yinghaoz1/tmdb-movie-dataset-analysis/master/tmdb-movies.csv)

This project demonstrates a complete, reproducible data pipeline:
- Downloads and organizes raw data
- Normalizes and cleans the dataset (proper type casting, duplicate removal, text cleaning)
- Performs exploratory analysis on movie data
- Generates structured outputs and summary reports
___
## Requirements (tasks)
1. Sort by release date descending
2. Filter vote_average > 7.5
3. Highest and lowest revenue
4. Total revenue
5. Top 10 most profitable movies
6. Director and actor with most movies
7. Top 10 Genre
___
## Key Insights Generated
````
TMDB MOVIES DATA ANALYSIS RESULTS
==================================================

Task 1: Movies sorted by release date (newest first)
   → Saved to: task1_sorted_release_desc.csv

Task 2: Movies with average vote > 7.5
   → Total movies: 350
   → Saved to: task2_high_rated.csv

Task 3: Highest and lowest revenue movies
   Highest revenue:
      Title : Avatar (2009)
      Revenue: $2,781,505,847
   Lowest revenue:
      Title : Wild Card (2015)
      Revenue: $0

Task 4: Total revenue of all movies
   Total revenue: $432,720,192,875

Task 5: Top 10 movies by profit
   → Saved detailed list to: task5_top10_profit.csv
   Preview (Top 5):
      1387. Avatar (2009) — Profit: $2,544,505,847
      4. Star Wars: The Force Awakens (2015) — Profit: $1,868,178,225
      5232. Titanic (1997) — Profit: $1,645,034,188
      1. Jurassic World (2015) — Profit: $1,363,528,810
      5. Furious 7 (2015) — Profit: $1,316,249,360

Task 6: Director and actor with most appearances
   Director with most movies: Woody Allen (45 movies)
   Actor with most movies   : Robert De Niro (72 movies)

Task 7: Number of movies by genre
   → Full list saved to: task7_genre_counts.csv
   Top 10 genres:
      Drama                : 4761 movies
      Comedy               : 3793 movies
      Thriller             : 2908 movies
      Action               : 2385 movies
      Romance              : 1712 movies
      Horror               : 1637 movies
      Adventure            : 1471 movies
      Crime                : 1355 movies
      Family               : 1231 movies
      Science Fiction      : 1230 movies
````
___
## Key features and Learnings

- **Python**
- **Pandas**
- **Poetry** library
- **Bash Shell**

___
## File Structure
```
csv_data_validation/
│
├── README.md
├── poetry.lock
├── pyproject.toml
├── execute_tasks.sh
│
├── src/
│   ├── __init__.py
│   ├── normalize_data.py
│   └── process_data.py
│
└── result/

```

## Installation & Usage
### 1. Clone Repo
~~~
git clone https://github.com/baonguyen-lq/Project2_data.git
~~~

### 2. Navigate to the project directory

~~~
cd Project2_data
~~~

### 3. Install dependencies

~~~
poetry install
~~~

### 4. Run script

~~~
chmod +x execute_tasks.sh
./execute_tasks.sh
~~~