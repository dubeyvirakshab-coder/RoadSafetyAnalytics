
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load state-level dataset
df = pd.read_csv("data/processed/rural_injuries_states_only.csv")

# Select year columns
year_columns = [str(year) for year in range(2006, 2017)]

# Calculate total injuries for each year
yearly_totals = df[year_columns].sum()

print("\nTOTAL RURAL INJURIES BY YEAR:")
print(yearly_totals)

# Find highest and lowest years
highest_year = yearly_totals.idxmax()
lowest_year = yearly_totals.idxmin()

print("\nHIGHEST INJURY YEAR:")
print(highest_year, yearly_totals[highest_year])

print("\nLOWEST INJURY YEAR:")
print(lowest_year, yearly_totals[lowest_year])

# Create line chart
sns.set_theme(style="whitegrid")

plt.figure(figsize=(12, 6))

sns.lineplot(
    x=yearly_totals.index,
    y=yearly_totals.values,
    marker="o",
    linewidth=2
)

plt.title(
    "Rural Road Injuries in India (2006–2016)",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Year")
plt.ylabel("Number of Injured Persons")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "visualizations/yearly_injury_trend.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nYearly trend chart saved successfully!")
