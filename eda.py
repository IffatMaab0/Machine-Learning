import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Load Dataset
# -----------------------------
data = pd.read_csv("YearMonthWiseReport_Cleaned.csv")

# -----------------------------
# Convert Date to datetime
# -----------------------------
data["Date"] = pd.to_datetime(data["Date"])

# -----------------------------
# Sort data by Date
# -----------------------------
data = data.sort_values(by="Date")

# -----------------------------
# Basic Information
# -----------------------------
print("\nFirst 5 Rows")
print(data.head())

print("\nDataset Info")
print(data.info())

print("\nStatistical Summary")
print(data.describe())

print("\nMissing Values")
print(data.isnull().sum())

print("\nDuplicate Rows")
print(data.duplicated().sum())

print("\nDuplicate Dates")
print(data["Date"].duplicated().sum())

# -----------------------------
# Histogram of Price
# -----------------------------
plt.figure(figsize=(8,5))
plt.hist(data["Price"], bins=20)
plt.title("Distribution of Wheat Prices")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.grid(True)
plt.show()

# -----------------------------
# Wheat Price Over Time
# -----------------------------
plt.figure(figsize=(14,6))
plt.plot(data["Date"], data["Price"], linewidth=2)
plt.title("Wheat Price Over Time")
plt.xlabel("Date")
plt.ylabel("Price")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()

# -----------------------------
# Box Plot
# -----------------------------
plt.figure(figsize=(6,6))
sns.boxplot(y=data["Price"])
plt.title("Box Plot of Wheat Prices")
plt.show()

# -----------------------------
# Average Price by Month Number
# -----------------------------
monthly_avg = data.groupby("Month_Number")["Price"].mean()

plt.figure(figsize=(8,5))
monthly_avg.plot(kind="bar")
plt.title("Average Wheat Price by Month")
plt.xlabel("Month")
plt.ylabel("Average Price")
plt.grid(True)
plt.show()

# -----------------------------
# Correlation Heatmap
# -----------------------------
numeric_data = data.select_dtypes(include=["number"])

plt.figure(figsize=(8,6))
sns.heatmap(numeric_data.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()