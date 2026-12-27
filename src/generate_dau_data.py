import pandas as pd
import numpy as np

dates = pd.date_range("2024-09-01", "2024-10-31", freq="D")
np.random.seed(42)

active_users = []

for i, date in enumerate(dates):
    weekend_effect = -80 if date.day_of_week >= 5 else 0
    noise = np.random.randint(-30, 31)
    users = 800 + (i * 5) + weekend_effect + noise
    active_users.append(max(users, 100))

df = pd.DataFrame({
    "Date": dates,
    "ActiveUsers": active_users,
    "DataType": "Synthetic"
})

df.to_csv("dataset/dau_data.csv", index=False)

print("DAU DATASET CREATED SUCCESSFULLY")
print("Total Records:", len(df))
print(df.head())
print("File: dataset/dau_data.csv")

