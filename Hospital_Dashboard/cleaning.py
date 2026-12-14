
import pandas as pd

df = pd.read_csv("hospital_admissions.csv")

print("Original Data:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

df = df.drop_duplicates()

df = df.dropna()

df.to_csv("cleaned_hospital_admissions.csv", index=False)

print("\nData cleaning completed!")
