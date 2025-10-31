import os
import pandas as pd

# === Configuration ===
folders = ["E13", "FSF", "INT", "TFP", "TWT"]
csv_files = ["followers.csv", "friends.csv", "users.csv"]  # tweets.csv ignored
output_dir = "combined_gephi"
os.makedirs(output_dir, exist_ok=True)

# Header mappings for Gephi
header_map = {
    "followers.csv": {"source_id": "Source", "target_id": "Target"},
    "friends.csv": {"source_id": "Source", "target_id": "Target"},
    "users.csv": {"user_id": "Id", "screen_name": "Label"}
}


def convert_float_to_int(df: pd.DataFrame) -> pd.DataFrame:
    """Convert float columns that contain integer-like values to real integers."""
    for col in df.select_dtypes(include=["float"]).columns:
        if df[col].dropna().apply(float.is_integer).all():
            df[col] = df[col].astype("Int64")  # keeps NaN as <NA>
    return df


for csv_name in csv_files:
    combined_data = []

    for folder in folders:
        file_path = os.path.join(folder, csv_name)
        if not os.path.exists(file_path):
            print(f"⚠️ Missing file: {file_path}")
            continue

        print(f"Reading {file_path} ...")
        df = pd.read_csv(file_path)
        df["source_folder"] = folder

        # Convert float → int
        df = convert_float_to_int(df)

        # Rename columns to be Gephi-compatible
        if csv_name in header_map:
            df = df.rename(columns=header_map[csv_name])

        combined_data.append(df)

    if not combined_data:
        print(f"❌ No data found for {csv_name}")
        continue

    combined_df = pd.concat(combined_data, ignore_index=True)

    # Final float → int conversion after concat
    combined_df = convert_float_to_int(combined_df)

    # Add edge type if applicable
    if "Source" in combined_df.columns and "Target" in combined_df.columns:
        combined_df["Type"] = "Directed"

    # Remove any accidental float-like IDs (force to integer if safe)
    if "Id" in combined_df.columns:
        combined_df["Id"] = combined_df["Id"].astype("Int64", errors="ignore")

    # Save result
    output_path = os.path.join(output_dir, f"{csv_name.replace('.csv', '')}_combined.csv")
    combined_df.to_csv(output_path, index=False)
    print(f"✅ Gephi-ready file saved: {output_path}")
