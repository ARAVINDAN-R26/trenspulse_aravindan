import pandas as pd
import json

data = {}
with open("data/trends__20260410.json", "r") as f:
    data = json.load(f)

# Flatten and skip None entries
data1 = []
for key, val in data.items():
    for value in val:
        if value is not None:       
            data1.append(value)     

df = pd.DataFrame(data1)
print("row count: ", len(df))

# Dropping any duplicated post_id's
df.drop_duplicates(subset="post_id", inplace=True)

# Drop all rows that has post_id or title or score as NULL
df.dropna(subset=["post_id", "title", "score"], inplace=True)

# Convert score and num_comments to integer
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)

# Get rows with scores >= 5
df = df[df["score"] >= 5]

# Remove title that has extra white spaces
df["title"] = df["title"].str.strip()   

print("Rows remaining after cleaning: ", len(df))

fname = "data/trends_clean.csv"

df.to_csv(fname, index=False)          

print("Rows saved:", len(df))
print("Value counts per category:\n", df["category"].value_counts())