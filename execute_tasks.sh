#!/bin/bash
# ================================================
# TMDB Movies Data Pipeline Script
# Runs: download data → normalize → process & generate results
# ================================================

set -e  # Exit immediately if any command fails

echo "================================================"
echo "Starting TMDB Movies Data Pipeline"
echo "================================================"

# 1. Create raw data directory if it doesn't exist
echo "[1/4] Creating data/raw directory..."
mkdir -p data/raw
cd data/raw

# 2. Download the dataset
DATA_FILE="tmdb-movies.csv"
DATA_URL="https://raw.githubusercontent.com/yinghaoz1/tmdb-movie-dataset-analysis/master/tmdb-movies.csv"

if [ -f "$DATA_FILE" ]; then
    echo "[2/4] Dataset already exists: $DATA_FILE (skipping download)"
else
    echo "[2/4] Downloading dataset from GitHub..."
    wget -O "$DATA_FILE" "$DATA_URL"
    echo "   Downloaded: $DATA_FILE ($(du -h $DATA_FILE | cut -f1))"
fi

# 3. Return to project root
cd ../..

# 4. Run data normalization
echo "[3/4] Running data normalization..."
poetry run python src/normalize_data.py

# 5. Run main processing and generate results
echo "[4/4] Running data processing and analysis..."
poetry run python src/process_data.py
echo "================================================"
echo "Pipeline completed successfully!"
echo ""
echo "Outputs generated:"
echo "   • data/raw/tmdb-movies.csv          → Raw input data"
echo "   • clean.csv (or verified_clean.csv) → Cleaned data"
echo "   • task1_sorted_release_desc.csv"
echo "   • task2_high_rated.csv"
echo "   • task5_top10_profit.csv"
echo "   • task7_genre_counts.csv"
echo "   • results_summary.txt               → Summary of all results"
echo "================================================"