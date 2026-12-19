import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("dataset/processed_phishing_data.csv")

print("Dataset Overview")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

# 1. Phishing vs Legitimate URLs
plt.figure(figsize=(7, 5))

sns.countplot(data=df, x="label")

plt.title("Phishing vs Legitimate URLs")
plt.xlabel("Label (0 = Phishing, 1 = Legitimate)")
plt.ylabel("Number of URLs")

plt.savefig("dataset/class_distribution.png")
plt.show()


# 2. URL Length Distribution
plt.figure(figsize=(8, 5))

sns.histplot(df["URLLength"], bins=40, kde=True)

plt.title("URL Length Distribution")
plt.xlabel("URL Length")
plt.ylabel("Frequency")

plt.savefig("dataset/url_length.png")
plt.show()


# 3. HTTPS Distribution
plt.figure(figsize=(7, 5))

sns.countplot(data=df, x="IsHTTPS", hue="label")

plt.title("HTTPS Usage in Phishing and Legitimate URLs")
plt.xlabel("HTTPS")
plt.ylabel("Count")

plt.savefig("dataset/https_distribution.png")
plt.show()


# 4. Correlation Heatmap
numeric_df = df.select_dtypes(include=["number"])

plt.figure(figsize=(12, 8))

sns.heatmap(
    numeric_df.corr(),
    cmap="coolwarm",
    annot=False
)

plt.title("Feature Correlation Heatmap")

plt.savefig("dataset/correlation_heatmap.png")
plt.show()

print("\nEDA Completed Successfully!")