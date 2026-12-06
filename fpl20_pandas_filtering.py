import pandas as pd

n = int(input().strip())
records = []

for _ in range(n):
    name, marks, attendance = input().strip().split()
    records.append({"name": name, "marks": int(marks), "attendance": int(attendance)})

df = pd.DataFrame(records)
eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)].copy()

if eligible.empty:
    print("No Eligible Students")
else:
    eligible = eligible.sort_values(by=["marks", "name"], ascending=[False, True])
    print("Eligible Students:")
    for _, row in eligible.iterrows():
        print(f"{row['name']} {row['marks']} {row['attendance']}")
    print(f"Total Eligible Count: {len(eligible)}")
