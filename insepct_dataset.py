import pandas as pd

# Load the dataset
df = pd.read_csv("dataset/PhiUSIIL_Phishing_URL_Dataset.csv")

# Display dataset shape
print("\n========== DATASET SHAPE ==========")
print(df.shape)

# Display first five rows
print("\n========== FIRST FIVE ROWS ==========")
print(df.head())

# Display all column names
print("\n========== COLUMN NAMES ==========")
print(df.columns.tolist())

# Display dataset information
print("\n========== DATASET INFORMATION ==========")
df.info()

# Check missing values
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

# Check duplicate records
print("\n========== DUPLICATE RECORDS ==========")
print(df.duplicated().sum())

# Check target distribution
print("\n========== TARGET DISTRIBUTION ==========")

if "label" in df.columns:
    print(df["label"].value_counts())
else:
    print("Label column not found. Check the column names.")

print("\n========== INSPECTION COMPLETED ==========")