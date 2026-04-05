import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset (sample CSV)
# You can replace this with your own dataset
df = pd.read_csv('data.csv')

print("Original Data:")
print(df.head())

# ---------------------------
# DATA CLEANING
# ---------------------------

# Handle missing values
df = df.dropna()

# Remove duplicates
df = df.drop_duplicates()

# Remove outliers (example: salary column)
if 'Salary' in df.columns:
    df = df[df['Salary'] < df['Salary'].quantile(0.95)]

print("\nCleaned Data:")
print(df.head())

# ---------------------------
# DATA VISUALIZATION
# ---------------------------

# 1. Histogram
plt.figure()
df.hist(figsize=(8,6))
plt.suptitle("Histogram of Dataset")
plt.show()

# 2. Correlation Heatmap
plt.figure()
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.show()

# 3. Scatter Plot (if columns exist)
if 'Age' in df.columns and 'Salary' in df.columns:
    plt.figure()
    sns.scatterplot(x='Age', y='Salary', data=df)
    plt.title("Age vs Salary")
    plt.show()

print("\nProject Completed Successfully!")