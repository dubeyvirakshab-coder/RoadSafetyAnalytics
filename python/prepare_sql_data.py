import pandas as pd

# Load state-level dataset
df = pd.read_csv("data/processed/rural_injuries_states_only.csv")

# Select yearly columns
year_columns = [str(year) for year in range(2006, 2017)]

# Convert wide format into long format
df_long = df.melt(
    id_vars=["States/UTs"],
    value_vars=year_columns,
    var_name="Year",
    value_name="Injured_Persons"
)

# Convert Year into integer
df_long["Year"] = df_long["Year"].astype(int)

# Save SQL-ready dataset
df_long.to_csv(
    "data/processed/rural_injuries_long.csv",
    index=False
)

print("\nSQL-READY DATA:")
print(df_long.head(10))

print("\nDATASET SHAPE:")
print(df_long.shape)

print("\nMISSING VALUES:")
print(df_long.isnull().sum())

print("\nSQL DATA FILE CREATED SUCCESSFULLY!")
