import pandas as pd

# ===========================
# Load Dataset
# ===========================
data = pd.read_csv("YearMonthWiseReport.csv")

# ===========================
# Basic EDA
# ===========================
print(data.head())
print(data.columns)
print(data.shape)

data.info()

print("\nMissing Values:")
print(data.isnull().sum())

print("\nDuplicate Rows:")
print(data.duplicated().sum())

print("\nUnique Values:")
print(data.nunique())

# ===========================
# Rename Columns
# ===========================
data.rename(columns={
    "textbox2": "Price",
    "textbox3": "Market",
    "CropNameUrdu": "Crop"
}, inplace=True)

print("\nColumns after renaming:")
print(data.columns)

# ===========================
# Clean Market Column
# ===========================
data["Market"] = data["Market"].str.replace("View Graph", "", regex=False)
data["Market"] = data["Market"].str.strip()

# ===========================
# Remove Constant Columns
# ===========================
data.drop(columns=["Market", "Crop"], inplace=True)

print("\nColumns after removing Market and Crop:")
print(data.columns)

# ===========================
# Convert Price to Numeric
# ===========================
data["Price"] = data["Price"].str.replace(",", "", regex=False)
data["Price"] = pd.to_numeric(data["Price"])

# ===========================
# Convert Date to Datetime
# ===========================
data["Date"] = pd.to_datetime(
    data["Date"],
    format="%d-%B-%Y"
)

# ===========================
# Feature Engineering
# ===========================

# Correct Year from Date
data["Year"] = data["Date"].dt.year

# Month Number (1-12)
data["Month_Number"] = data["Date"].dt.month

# Month Name
data["Month_Name"] = data["Date"].dt.month_name()

# Day of Month
data["Day"] = data["Date"].dt.day

# Day of Week (Monday=0, Sunday=6)
data["DayOfWeek"] = data["Date"].dt.dayofweek

# Quarter
data["Quarter"] = data["Date"].dt.quarter

# ===========================
# Final Check
# ===========================
print("\nFinal Dataset:")
print(data.head())

print("\nData Types:")
print(data.dtypes)

print("\nMissing Values:")
print(data.isnull().sum())

data.drop(columns=["Month", "Month_Name"], inplace=True)


# ===========================
# Save Cleaned Dataset
# ===========================
data.to_csv("YearMonthWiseReport_Cleaned.csv", index=False)

print("\n Cleaned dataset saved successfully!")