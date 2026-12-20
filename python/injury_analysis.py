
import pandas as pd

# Load cleaned state-level dataset
df = pd.read_csv("data/processed/rural_injuries_states_only.csv")

# 1. Top 10 states/UTs by injuries in 2016
top_10 = df.sort_values(
    by="2016",
    ascending=False
).head(10)

print("\nTOP 10 STATES/UTs WITH HIGHEST RURAL INJURIES IN 2016:")
print(top_10[["States/UTs", "2016"]].to_string(index=False))


# 2. Lowest 10 states/UTs by injuries in 2016
bottom_10 = df.sort_values(
    by="2016",
    ascending=True
).head(10)

print("\n10 STATES/UTs WITH LOWEST RURAL INJURIES IN 2016:")
print(bottom_10[["States/UTs", "2016"]].to_string(index=False))


# 3. Total rural injuries in 2016
total_injuries = df["2016"].sum()

print("\nTOTAL RURAL INJURIES IN 2016:")
print(total_injuries)


# 4. Average rural injuries in 2016
average_injuries = df["2016"].mean()

print("\nAVERAGE RURAL INJURIES:")
print(round(average_injuries, 2))


# 5. State with highest injuries
highest_state = df.loc[df["2016"].idxmax()]

print("\nHIGHEST INJURIES:")
print(highest_state["States/UTs"], highest_state["2016"])
