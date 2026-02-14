import pandas as pd

df = pd.read_csv("netflix.csv")

print("Before Cleaning")
print(df.isnull().sum())

# Remove duplicates
df = df.drop_duplicates()

# Fill missing country values (if any)
if 'Country' in df.columns:
    df['Country'] = df['Country'].fillna("Not Specified")

# Standardize text columns
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Save cleaned file
df.to_csv("cleaned_netflix.csv", index=False)

print("Cleaning Completed Successfully")
