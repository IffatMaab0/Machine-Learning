import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv("YearMonthWiseReport_Cleaned.csv")

print(data.head())
print(data.info())
print(data.describe())

plt.figure(figsize=(8,5))
plt.hist(data["Price"], bins=20)
plt.title("Distribution of Wheat Prices")
plt.xlabel("Price")
plt.ylabel("Frequency")
plt.show()