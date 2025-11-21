import pandas as pd
import numpy as np

# Load data
df = pd.read_csv("data.csv")

print("===== RAW DATA =====")
print(df.head())

# Step 1: Summary Statistics
print("\n===== SUMMARY STATISTICS =====")
print(df.describe(include='all'))

# Step 2: Missing Value Check
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Step 3: Handling Missing Values
df['Age'].fillna(df['Age'].median(), inplace=True)
df['Annual_Income'].fillna(df['Annual_Income'].mean(), inplace=True)
df['Spending_Score'].fillna(df['Spending_Score'].mean(), inplace=True)
df['Gender'].fillna("Unknown", inplace=True)

print("\n===== AFTER CLEANING MISSING VALUES =====")
print(df)

# Step 4: Correlation Analysis
print("\n===== CORRELATION MATRIX =====")
print(df.corr(numeric_only=True))

# Step 5: Export Cleaned File
df.to_csv("cleaned_data.csv", index=False)
print("\nCleaned data exported as cleaned_data.csv")
