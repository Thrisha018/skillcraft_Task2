import pandas as pd

# Load CSV dataset
df = pd.read_csv("Global_Superstore2.csv", encoding='latin1')

# Display first 5 rows
print(df.head())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Fill missing values
df.ffill(inplace=True)

# Convert Order Date column
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)

# Save cleaned dataset
df.to_csv("Cleaned_Global_Superstore.csv", index=False)

print("\nData Cleaning Completed Successfully")