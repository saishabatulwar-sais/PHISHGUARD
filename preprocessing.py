import pandas as pd
import numpy as np

# Step 1: Load dataset
df = pd.read_csv(
    "dataset/PhiUSIIL_Phishing_URL_Dataset.csv"
)

print("Original Dataset Shape:", df.shape)

# Step 2: Remove duplicate records
df = df.drop_duplicates()

print("After Removing Duplicates:", df.shape)

# Step 3: Select URL-based features
features = [
    "URLLength",
    "IsDomainIP",
    "TLDLength",
    "NoOfSubDomain",
    "HasObfuscation",
    "NoOfObfuscatedChar",
    "ObfuscationRatio",
    "NoOfLettersInURL",
    "LetterRatioInURL",
    "NoOfDigitsInURL",
    "DigitRatioInURL",
    "NoOfEqualsInURL",
    "NoOfQMarkInURL",
    "NoOfAmpersandInURL",
    "NoOfOtherSpecialCharsInURL",
    "SpacialCharRatioInURL",
    "IsHTTPS"
]

# Check available columns
available_features = [
    col for col in features if col in df.columns
]

print("\nSelected Features:")
print(available_features)

# Step 4: Keep URL, features and target
selected_columns = ["URL"] + available_features + ["label"]

df = df[selected_columns].copy()

# Step 5: Handle missing values
df = df.replace([np.inf, -np.inf], np.nan)

df = df.dropna(subset=["URL", "label"])

for col in available_features:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df[col] = df[col].fillna(df[col].median())

# Step 6: Separate legitimate and phishing URLs
print("\nTarget Distribution:")
print(df["label"].value_counts())

# Step 7: Save processed dataset
df.to_csv(
    "dataset/processed_phishing_data.csv",
    index=False
)

print("\nPreprocessing Completed!")
print("Final Dataset Shape:", df.shape)

print("\nProcessed dataset saved successfully!")