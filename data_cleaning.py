
import pandas as pd
import numpy as np
import os


input_file = "student_dataset.csv"
output_file = "cleaned_student_dataset.csv"

df = pd.read_csv(input_file)

print("DATASET LOADED SUCCESSFULLY")
print("Original Dataset Shape:", df.shape)


# --------------------------------
# 2. Display First Five Rows
# --------------------------------

print("\nFirst 5 Rows:")
print(df.head())


# --------------------------------
# 3. Dataset Information
# --------------------------------

print("\nDataset Information:")
df.info()


# --------------------------------
# 4. Check Missing Values
# --------------------------------

print("\nMissing Values:")
print(df.isnull().sum())


# --------------------------------
# 5. Check Duplicate Records
# --------------------------------

print("\nDuplicate Records:")
print(df.duplicated().sum())


# --------------------------------
# 6. Clean Column Names
# --------------------------------

df.columns = (
    df.columns
    .str.strip()
    .str.replace(" ", "_")
    .str.lower()
)

print("\nUpdated Column Names:")
print(df.columns)


# --------------------------------
# 7. Remove Duplicate Records
# --------------------------------

df = df.drop_duplicates()

print("\nDuplicates After Cleaning:")
print(df.duplicated().sum())


# --------------------------------
# 8. Handle Missing Values
# --------------------------------

# Numerical columns - fill with median
numeric_columns = df.select_dtypes(
    include=np.number
).columns

for col in numeric_columns:
    if df[col].isnull().any():
        df[col] = df[col].fillna(df[col].median())


# Categorical columns - fill with mode
categorical_columns = df.select_dtypes(
    include="object"
).columns

for col in categorical_columns:
    if df[col].isnull().any():
        mode_values = df[col].mode()

        if not mode_values.empty:
            df[col] = df[col].fillna(mode_values[0])


# --------------------------------
# 9. Remove Extra Spaces
# --------------------------------

for col in categorical_columns:
    df[col] = df[col].apply(
        lambda x: x.strip() if isinstance(x, str) else x
    )


# --------------------------------
# 10. Check Data Types
# --------------------------------

print("\nData Types:")
print(df.dtypes)


# --------------------------------
# 11. Statistical Summary
# --------------------------------

print("\nStatistical Summary:")
print(df.describe())


# --------------------------------
# 12. Verify Missing Values
# --------------------------------

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())


# --------------------------------
# 13. Save Cleaned Dataset
# --------------------------------

df.to_csv(output_file, index=False)

print("\nCLEANING COMPLETED SUCCESSFULLY!")

print("Cleaned Dataset Shape:", df.shape)

print("Cleaned Dataset Saved As:", output_file)







