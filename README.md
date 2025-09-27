# Solar Plant Performance Analysis

## 📊 Project Overview
This project processes solar plant performance data (PR - Performance Ratio and GHI - Global Horizontal Irradiance) and generates visualizations to analyze plant performance from July 2019 to March 2022.

## ✅ Assignment Requirements Met
- **Data Processing**: Single CSV with 982 rows (Date, GHI, PR)
- **Single Functions**: One preprocessing function, one visualization function
- **Visualization**: 
  - 30-day moving average (red line)
  - Budget line with 0.8 percentage points annual reduction (dark green line)
  - Color-coded scatter points by GHI values
  - Points above budget calculation
  - Statistics in bottom-right corner
- **Bonus**: Date range filtering capability

## 🚀 Quick Start
```bash
# Install dependencies
pip install -r requirements.txt

# Run analysis (full dataset)
python solar_analysis_final_corrected.py

# Run with date filtering (bonus feature)
python solar_analysis_final_corrected.py --start_date "2020-01-01" --end_date "2021-12-31"