
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("data/processed/rural_injuries_states_only.csv")

# Select top 10 states
top_10 = df.nlargest(10, "2016").copy()

# Sort for horizontal bar chart
top_10 = top_10.sort_values("2016", ascending=True)

# Set chart style
sns.set_theme(style="whitegrid")

# Create chart
plt.figure(figsize=(12, 7))

sns.barplot(
    data=top_10,
    x="2016",
    y="States/UTs",
    color="steelblue"
)

# Add chart title and labels
plt.title(
    "Top 10 States/UTs by Rural Road Injuries (2016)",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Number of Injured Persons", fontsize=12)
plt.ylabel("States/UTs", fontsize=12)

# Add value labels
for index, value in enumerate(top_10["2016"]):
    plt.text(value + 300, index, str(value), va="center")

plt.tight_layout()

# Save chart
plt.savefig(
    "visualizations/top_10_rural_injuries_2016.png",
    dpi=300,
    bbox_inches="tight"
)

# Display chart
plt.show()

print("Chart saved successfully!")
