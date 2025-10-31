import pandas as pd
import os

# Base directory containing all campaign folders
base_dir = r'E:\IIT-D\Sem1\SNA-ELL8200\Project\cresci-2015-sampled-small'
campaign_folders = ['E13.csv', 'FSF.csv', 'INT.csv', 'TFP.csv', 'TWT.csv']

all_nodes = []
all_edges = []

for folder_name in campaign_folders:
    folder_path = os.path.join(base_dir, folder_name)

    # Load users.csv with all attributes
    users_path = os.path.join(folder_path, 'users.csv')
    users = pd.read_csv(users_path)
    users['campaign'] = folder_name.replace('.csv','')  # add campaign as attribute for nodes
    all_nodes.append(users)

    # Load edges - choose friends or followers; here choose 'followers.csv'
    edges_path = os.path.join(folder_path, 'followers.csv')
    edges = pd.read_csv(edges_path)
    
    # Rename columns for Gephi format, add campaign attribute if desired (optional)
    edges = edges.rename(columns={'source_id': 'Source', 'target_id': 'Target'})
    edges['campaign'] = folder_name.replace('.csv','')
    all_edges.append(edges)

# Combine all campaigns
combined_nodes = pd.concat(all_nodes).drop_duplicates(subset='id').reset_index(drop=True)
combined_edges = pd.concat(all_edges).reset_index(drop=True)

# Gephi expects 'Id' and 'Label' for nodes, plus any attribute columns
combined_nodes = combined_nodes.rename(columns={'id': 'Id', 'screen_name': 'Label'})

# Save output files for Gephi import
combined_nodes.to_csv('combined_cresci_gephi_nodes.csv', index=False)
combined_edges.to_csv('combined_cresci_gephi_edges.csv', index=False)
