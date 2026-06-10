import pandas as pd

# Read dataset
df = pd.read_excel("Dataset for Data Analytics (2).xlsx")

# Dataset information
df.info()

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Summary statistics
print("\nSummary Statistics:")
print(df.describe())

# Product distribution
print("\nProducts:")
print(df["Product"].value_counts())

# Payment methods
print("\nPayment Methods:")
print(df["PaymentMethod"].value_counts())

# Correlation
print("\nCorrelation:")
print(df[["Quantity","UnitPrice","TotalPrice"]].corr())

print("\nEDA completed successfully!")