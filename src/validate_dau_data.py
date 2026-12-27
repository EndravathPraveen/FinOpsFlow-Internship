import pandas as pd

df = pd.read_csv("dataset/dau_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

print("DAU DATA VALIDATION")
print("=" * 40)
print("Total Records:", len(df))
print("Missing Values:", df.isnull().sum().sum())
print("Duplicate Dates:", df["Date"].duplicated().sum())
print("Invalid Active Users:", (df["ActiveUsers"] <= 0).sum())
print("Start Date:", df["Date"].min().date())
print("End Date:", df["Date"].max().date())
print("Minimum Active Users:", df["ActiveUsers"].min())
print("Maximum Active Users:", df["ActiveUsers"].max())

if df.isnull().sum().sum() == 0 and df["Date"].duplicated().sum() == 0 and (df["ActiveUsers"] <= 0).sum() == 0:
    print("VALIDATION PASSED")
else:
    print("VALIDATION FAILED")
