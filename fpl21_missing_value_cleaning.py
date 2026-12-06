import pandas as pd

n = int(input().strip())
records = []

for _ in range(n):
    parts = input().strip().split()
    category = parts[0]
    value = parts[1] if len(parts) > 1 else "NA"
    records.append({"category": category, "value": value})

df = pd.DataFrame(records)
df["value"] = pd.to_numeric(df["value"], errors="coerce")

missing_count = int(df["value"].isna().sum())
df["value"] = df["value"].fillna(df.groupby("category")["value"].transform("mean"))

print(f"Missing values filled: {missing_count}")

category_means = df.groupby("category")["value"].mean().sort_index()
print("Category Averages:")
for cat, avg in category_means.items():
    print(f"{cat}: {avg:.2f}")

df.to_csv("cleaned_data.csv", index=False)
