import pandas as pd

columns = [
    "age","sex","cp","trestbps","chol","fbs",
    "restecg","thalach","exang","oldpeak",
    "slope","ca","thal","target"
]

df = pd.read_csv("processed.cleveland.data", names=columns)

# Replace missing values marked as '?'
df = df.replace("?", pd.NA)

# Convert numeric columns
for col in df.columns:
    df[col] = pd.to_numeric(df[col])

# Drop missing rows
df = df.dropna()

# Convert target: 0 = no disease, 1+ = disease
df["target"] = df["target"].apply(lambda x: 1 if x > 0 else 0)

df.to_csv("heart.csv", index=False)

print("Clean heart.csv created successfully")