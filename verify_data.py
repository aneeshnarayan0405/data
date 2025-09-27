import pandas as pd

# Checking the combined CSV
df = pd.read_csv('combined_solar_data.csv')
print(f"Rows in combined data: {len(df)}")
print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")

# Checking for duplicates
duplicates = df.duplicated('Date').sum()
print(f"Duplicate dates: {duplicates}")

# Checking the data quality
print(f"PR range: {df['PR'].min():.1f}% to {df['PR'].max():.1f}%")
print(f"GHI range: {df['GHI'].min():.1f} to {df['GHI'].max():.1f}")

# Checking if we have continuous dates
df['Date'] = pd.to_datetime(df['Date'])
date_range = pd.date_range(start=df['Date'].min(), end=df['Date'].max())
missing_dates = len(date_range) - len(df)
print(f"Missing dates: {missing_dates}")