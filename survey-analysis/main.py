import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/survey_data.csv", encoding='latin-1')

# Show first 5 rows
print(df.head())

# Basic info
print("\nDataset Info:")
df.info()
# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicates
df.drop_duplicates(inplace=True)

# Fill missing values
df.fillna("Not Answered", inplace=True)

# Example: value counts of first question
column_name = df.columns[1]  # Change this later if needed

print(f"\nValue Counts for {column_name}:")
print(df[column_name].value_counts())

# Simple visualization
sns.countplot(data=df, x=column_name)
plt.xticks(rotation=45)
plt.title(f"Responses for {column_name}")
plt.tight_layout()
plt.show()