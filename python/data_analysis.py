
import pandas as pd
import numpy as np

# Load the road safety dataset
file_path = "data/raw/Rural_Persons_Injured_2006-16.csv"

df = pd.read_csv(file_path)

# Display first five rows
print("\nFIRST FIVE ROWS:")
print(df.head())

# Dataset dimensions
print("\nDATASET SHAPE:")
print(df.shape)

# Column names
print("\nCOLUMN NAMES:")
print(df.columns.tolist())

# Data types
print("\nDATA TYPES:")
print(df.dtypes)

# Missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Statistical summary
print("\nSTATISTICAL SUMMARY:")
print(df.describe())


# Identify rows containing missing values
print("\nROWS WITH MISSING VALUES:")

missing_rows = df[df.isnull().any(axis=1)]

print(missing_rows.to_string(index=False))

# Check duplicate rows
print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

# Display all state and UT names
print("\nALL STATES AND UTs:")
print(df["States/UTs"].to_string(index=False))


# STEP 7: DATA CLEANING

# Remove unnecessary spaces from state names
df["States/UTs"] = df["States/UTs"].str.strip()

# Separate All India aggregate from state-level records
df_states = df[df["States/UTs"] != "All India"].copy()

# Save cleaned datasets
df.to_csv(
    "data/processed/rural_injuries_cleaned.csv",
    index=False
)

df_states.to_csv(
    "data/processed/rural_injuries_states_only.csv",
    index=False
)

print("\nCLEANING COMPLETED!")

print("Full dataset shape:", df.shape)
print("State-level dataset shape:", df_states.shape)

print("\nTelangana historical missing values:")
print(df_states[df_states["States/UTs"] == "Telangana"].isnull().sum())

print("\nCleaned files saved successfully!")
