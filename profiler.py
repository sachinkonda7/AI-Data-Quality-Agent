import pandas as pd
import json

def profile_dataframe(filepath):
    """
    Reads a CSV file and produces a quality report.
    Returns a dictionary describing all detected issues.
    """
    df = pd.read_csv(filepath)
    report = {
        "file": filepath,
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "columns": {}
    }

    for col in df.columns:
        col_info = {
            "dtype": str(df[col].dtype),
            "null_count": int(df[col].isnull().sum()),
            "null_percent": round(df[col].isnull().mean() * 100, 2),
            "unique_values": int(df[col].nunique()),
            "sample_values": df[col].dropna().head(3).tolist()
        }
        # Flag columns with more than 10% nulls
        if col_info["null_percent"] > 10:
            col_info["issue"] = "HIGH NULL RATE"
        report["columns"][col] = col_info

    return report

# Test it:
if __name__ == "__main__":
    result = profile_dataframe("data/orders.csv")
    print(json.dumps(result, indent=2))