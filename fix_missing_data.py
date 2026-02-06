import pandas as pd
import numpy as np
import os

def create_dummy_data(filename="data_with_issues.xlsx"):
    """Creates a dummy Excel file matching the user's likely structure (based on logs)."""
    data = {
        "SL NO": [1, 2, 3, 4, 5],
        "TEAM": [np.nan, np.nan, np.nan, "Power Management", "Power Management"],
        "BF CODE": ["BF92210", "BF92210", "BF92210", "BF92640", "BF92640"],
        "CONTACT": [np.nan, np.nan, np.nan, "Sowmya Rao", "Sowmya Rao"]
    }
    # Add a case where we can infer from another row
    data["SL NO"].append(6)
    data["TEAM"].append("Communication Team")
    data["BF CODE"].append("BF92210") # Matches the first 3 rows!
    data["CONTACT"].append("John Doe")

    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
    print(f"Created dummy file: {filename}")
    return filename

def fix_data(input_file, output_file="fixed_data.xlsx"):
    if not os.path.exists(input_file):
        print(f"Error: File {input_file} not found.")
        return

    print(f"Reading {input_file}...")
    df = pd.read_excel(input_file)
    
    print("\n--- Original Data Head ---")
    print(df.head(10))
    
    # Identify key columns
    # We look for columns that might be the ID (like 'BF CODE') and columns to fill ('TEAM', 'CONTACT')
    id_col = "BF CODE" if "BF CODE" in df.columns else "Project ID"
    
    cols_to_fill = []
    for col in ["TEAM", "Team Name", "CONTACT", "Contact Person"]:
        if col in df.columns:
            cols_to_fill.append(col)
            
    if not cols_to_fill:
        print("Could not find Team or Contact columns to fix.")
        return

    print(f"\nUsing ID Column: {id_col}")
    print(f"Columns to fix: {cols_to_fill}")

    # Fix Strategy: Group by ID and fill missing values within the group
    # This works if at least ONE row in the group has the correct data.
    if id_col in df.columns:
        print(f"Applying Grouped Fill based on {id_col}...")
        for col in cols_to_fill:
            # ffill() then bfill() ensures that if data exists anywhere in the group, it propagates to all
            df[col] = df.groupby(id_col)[col].transform(lambda x: x.ffill().bfill())
    
    # Fallback: Forward Fill (if data is sorted by group but no common ID)
    print("Applying Forward Fill (Fallback)...")
    df[cols_to_fill] = df[cols_to_fill].ffill()

    # Final cleanup
    df[cols_to_fill] = df[cols_to_fill].fillna("Unknown")

    print("\n--- Fixed Data Head ---")
    print(df.head(10))
    
    df.to_excel(output_file, index=False)
    print(f"\nSaved fixed data to: {output_file}")

if __name__ == "__main__":
    # 1. Create dummy data
    input_filename = create_dummy_data()
    
    # 2. Apply the fix
    fix_data(input_filename)
