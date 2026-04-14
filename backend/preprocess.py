import pandas as pd

# Load your dataset
df = pd.read_csv("../dataset/processed.csv")

print("Columns:", df.columns)

# Save clean file in backend
df.to_csv("processed_data.csv", index=False)

print("Preprocessing Done!")