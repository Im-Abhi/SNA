import pandas as pd

# === Input files ===
users_file = "combined_gephi/users_combined.csv"
followers_file = "combined_gephi/followers_combined.csv"
friends_file   = "combined_gephi/friends_combined.csv"

# === Load users ===
users_df = pd.read_csv(users_file)

# Ensure the user IDs are integers
users_set = set(users_df['id'].dropna().astype(int))  # ✅ CHANGED: 'id' -> 'Id' for consistency

# === Load edges ===
followers_df = pd.read_csv(followers_file)
friends_df   = pd.read_csv(friends_file)

# Convert Source/Target to int
for df in [followers_df, friends_df]:
    df['Source'] = pd.to_numeric(df['Source'], errors='coerce').dropna().astype(int)
    df['Target'] = pd.to_numeric(df['Target'], errors='coerce').dropna().astype(int)

# === Remove duplicate edges (Source-Target pairs) ===
followers_df = followers_df.drop_duplicates(subset=['Source','Target'])  # ✅ CHANGED
friends_df   = friends_df.drop_duplicates(subset=['Source','Target'])    # ✅ CHANGED

# === Optional: Aggregate weights instead of dropping duplicates ===
# Uncomment if you want to preserve counts of repeated edges
# followers_df = followers_df.groupby(['Source','Target'], as_index=False).size().rename(columns={'size':'Weight'})
# friends_df   = friends_df.groupby(['Source','Target'], as_index=False).size().rename(columns={'size':'Weight'})

# === Filter edges to keep only nodes present in users.csv ===
followers_filtered = followers_df[
    (followers_df['Source'].isin(users_set)) &
    (followers_df['Target'].isin(users_set))
]

friends_filtered = friends_df[
    (friends_df['Source'].isin(users_set)) &
    (friends_df['Target'].isin(users_set))
]

# === Save filtered edges ===
followers_filtered.to_csv("combined_gephi/followers_filtered.csv", index=False)
friends_filtered.to_csv("combined_gephi/friends_filtered.csv", index=False)

print(f"✅ Followers edges: {len(followers_filtered)} kept")
print(f"✅ Friends edges:   {len(friends_filtered)} kept")
