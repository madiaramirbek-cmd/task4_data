import pandas as pd
import os
import hashlib

def normalize(x):
    return str(x).strip().lower() if pd.notna(x) else ""


def user_signature(row):
    base = f"{normalize(row['name'])}|{normalize(row['phone'])}"
    return hashlib.md5(base.encode()).hexdigest()


def load_data(folder_path):
    files = [f for f in os.listdir(folder_path) if f.endswith(".csv")]
    dfs = []

    for file in files:
        df = pd.read_csv(os.path.join(folder_path, file))
        dfs.append(df)

    return pd.concat(dfs, ignore_index=True)


def compute_metrics(df):
    df["user_key"] = df.apply(user_signature, axis=1)

    unique_users = df["user_key"].nunique()

    clusters = df.groupby("user_key")["id"].apply(list)

    largest_cluster = max(clusters, key=lambda x: len(x))

    top_user = df["user_key"].value_counts().idxmax()

    return {
        "unique_users": unique_users,
        "clusters_count": len(clusters),
        "largest_cluster": largest_cluster,
        "top_user_ids": df[df["user_key"] == top_user]["id"].tolist()
    }