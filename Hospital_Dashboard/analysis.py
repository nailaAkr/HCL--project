
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cleaned_hospital_admissions.csv")

print("Total Patients:", len(df))

print("Average Age:", df["age"].mean())

print("Total Revenue:", df["billing_amount"].sum())

print("\nDepartment-wise Patients:")
print(df["department"].value_counts())

df["department"].value_counts().plot(kind="bar")

plt.title("Patients by Department")
plt.xlabel("Department")
plt.ylabel("Number of Patients")

plt.tight_layout()
plt.show()
