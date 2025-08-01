import pandas as pd
import os

# Define paths
input_folder = "data/company-wise"
output_file = "data/merged_csv"

# Create a list to hold individual DataFrames
all_data = []

# Loop through each CSV file in the input folder
for filename in os.listdir(input_folder):
    if filename.endswith(".csv"):
        filepath = os.path.join(input_folder, filename)
        symbol = filename.replace(".csv", "")
        try:
            df = pd.read_csv(filepath)
            df["symbol"] = symbol  # Add a column for company symbol
            all_data.append(df)
        except Exception as e:
            print(f"Failed to read {filename}: {e}")

# Combine all DataFrames
merged_df = pd.concat(all_data, ignore_index=True)

# Save to final.csv
merged_df.to_csv(output_file, index=False)
print(f"Merged CSV saved to: {output_file}")
