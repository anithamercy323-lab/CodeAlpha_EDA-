import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("books_data.csv")

print("=" * 50)
print("FIRST 5 ROWS")
print(df.head())

print("\n" + "=" * 50)
print("DATASET INFORMATION")
print(df.info())

print("\n" + "=" * 50)
print("STATISTICAL SUMMARY")
print(df.describe(include='all'))

print("\n" + "=" * 50)
print("MISSING VALUES")
print(df.isnull().sum())

# -----------------------------
# Clean Price Column
# -----------------------------
# Extract only the numeric part from the Price column
df["Price"] = df["Price"].str.extract(r'(\d+\.\d+)').astype(float)

print("\n" + "=" * 50)
print("AVERAGE PRICE")
print(f"Average Price: £{df['Price'].mean():.2f}")

# Most Expensive Book
highest = df.loc[df["Price"].idxmax()]

print("\n" + "=" * 50)
print("MOST EXPENSIVE BOOK")
print(highest)

# Availability Count
print("\n" + "=" * 50)
print("AVAILABILITY COUNT")
print(df["Availability"].value_counts())

# -----------------------------
# Visualization 1
# -----------------------------
plt.figure(figsize=(8,5))
sns.histplot(df["Price"], bins=10, kde=True)
plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("charts/price_distribution.png")
plt.show()

# -----------------------------
# Visualization 2
# -----------------------------
plt.figure(figsize=(6,4))
df["Availability"].value_counts().plot(kind="bar")
plt.title("Book Availability")
plt.xlabel("Availability")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("charts/availability.png")
plt.show()

print("\n✅ EDA Completed Successfully!")
print("Charts saved in the 'charts' folder.")