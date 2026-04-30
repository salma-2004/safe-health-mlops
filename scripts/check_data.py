import pandas as pd
import sys

df = pd.read_csv("data/patients.csv")

required_columns = ["age", "blood_pressure", "risk"]

for col in required_columns:
    if col not in df.columns:
        print(f"Missing column: {col}")
        sys.exit(1)

if df.isnull().sum().sum() > 0:
    print("Dataset contains null values")
    sys.exit(1)

print("Data validation passed successfully!")