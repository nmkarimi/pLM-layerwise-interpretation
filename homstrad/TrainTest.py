import os
import pandas as pd
from sklearn.model_selection import train_test_split

# Output directory path
OUTPUT_DIR = "/content/drive/MyDrive/StructPredict"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Read Excel file
df = pd.read_excel("/content/drive/MyDrive/TMscore_structures.xlsx")

# Remove family column
df = df.drop(columns=["family"], errors="ignore")

# Drop rows with NaN values in any column
df = df.dropna()

X = df.drop(columns=["TM_score"])
y = df["TM_score"]

# Split data into train and test sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

train_df = pd.concat([X_train, y_train], axis=1)
train_df.to_excel(os.path.join(OUTPUT_DIR, "train_pairs.xlsx"), index=False)

test_df = pd.concat([X_test, y_test], axis=1)
test_df.to_excel(os.path.join(OUTPUT_DIR, "test_pairs.xlsx"), index=False)

print(f"Total data count: {len(df)}")
print(f"Training data count: {len(train_df)}")
print(f"Test data count: {len(test_df)}")
print("train_pairs.xlsx and test_pairs.xlsx have been saved successfully.")
print("Done!")
