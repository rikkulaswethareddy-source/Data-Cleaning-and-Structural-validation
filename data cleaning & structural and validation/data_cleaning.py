import pandas as pd
import numpy as np

# Load dataset
data = pd.read_csv("data.csv")

# Display original data
print("Original Dataset:")
print(data)

# Check info
print("\nDataset Info:")
print(data.info())

# Missing values
print("\nMissing Values:")
print(data.isnull().sum())

# Fill missing values
data["Age"] = data["Age"].fillna(data["Age"].mean())
data["Salary"] = data["Salary"].fillna(data["Salary"].mean())

# Remove duplicates
data = data.drop_duplicates()

# Remove spaces
data["Name"] = data["Name"].str.strip()

# Convert lowercase
data["City"] = data["City"].str.lower()

# Remove invalid ages
data = data[data["Age"] >= 0]

# Convert datatypes
data["Age"] = data["Age"].astype(int)
data["Salary"] = data["Salary"].astype(float)

# Structural validation
required_columns = ["Name", "Age", "City", "Salary"]

for col in required_columns:
    if col in data.columns:
        print(f"{col} exists")
    else:
        print(f"{col} missing")

# Display cleaned data
print("\nCleaned Dataset:")
print(data)

# Save cleaned dataset
data.to_csv("cleaned_data.csv", index=False)

print("\nData Cleaning Completed Successfully!")