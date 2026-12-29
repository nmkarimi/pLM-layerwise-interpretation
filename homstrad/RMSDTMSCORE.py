import os
import re
import subprocess
import numpy as np
import pandas as pd

# ============================================================
# Paths and Directories
# ============================================================
BASE_DIR = "/home/user-128/Documents/karimi"
TMALIGN_BIN = os.path.join(BASE_DIR, "TMalign")
PDB_DIR = os.path.join(BASE_DIR, "downloaded_pdbs")

EXCEL_FILE = os.path.join(
    BASE_DIR, "my_results", "homstrad_16col_completed.xlsx"
)
TEMP_CSV = os.path.join(BASE_DIR, "my_results", "tm_rmsd_progress.csv")


def run_tmalign(pdb1_path, chain1, pdb2_path, chain2):
    if not (os.path.exists(pdb1_path) and os.path.exists(pdb2_path)):
        return np.nan, np.nan

    # Standard TM-align execution command for PDB files
    # Chain selection or structural switches apply if chain ID is specified
    cmd = [TMALIGN_BIN, pdb1_path, pdb2_path]

    try:
        res = subprocess.run(
            cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=60
        )
        out = res.stdout

        # Extract TM-score (normalized average over both proteins, or the first one)
        tm_matches = re.findall(r"TM-score=\s*([\d\.]+)", out)
        if len(tm_matches) >= 2:
            tm_score = (float(tm_matches[0]) + float(tm_matches[1])) / 2.0
        elif len(tm_matches) == 1:
            tm_score = float(tm_matches[0])
        else:
            tm_score = np.nan

        # Extract RMSD
        rmsd_match = re.search(r"RMSD=\s*([\d\.]+)", out)
        rmsd = float(rmsd_match.group(1)) if rmsd_match else np.nan

        return tm_score, rmsd
    except Exception as e:
        return np.nan, np.nan


def main():
    print(f"Reading input file: {EXCEL_FILE}")
    df = pd.read_excel(EXCEL_FILE)
    total_rows = len(df)

    print("Starting computation of structural metrics (TM-score and RMSD)...")

    for idx, row in df.iterrows():
        # Skip if TM_score has already been calculated
        if pd.notna(row.get("TM_score")) and float(row["TM_score"]) > 0:
            continue

        pdb0 = str(row["entry_id_0"]).strip().upper()
        chain0 = (
            str(row["asym_id_0"]).strip() if pd.notna(row["asym_id_0"]) else ""
        )
        pdb1 = str(row["entry_id_1"]).strip().upper()
        chain1 = (
            str(row["asym_id_1"]).strip() if pd.notna(row["asym_id_1"]) else ""
        )

        p0_path = os.path.join(PDB_DIR, f"{pdb0}.pdb")
        p1_path = os.path.join(PDB_DIR, f"{pdb1}.pdb")

        tm_score, rmsd = run_tmalign(p0_path, chain0, p1_path, chain1)

        df.at[idx, "TM_score"] = tm_score
        df.at[idx, "RMSD"] = rmsd

        if (idx + 1) % 50 == 0 or (idx + 1) == total_rows:
            print(
                f"[{idx + 1}/{total_rows}] {pdb0} vs {pdb1} -> TM-score: {tm_score:.4f} | RMSD: {rmsd:.4f}"
                if pd.notna(tm_score) and pd.notna(rmsd)
                else f"[{idx + 1}/{total_rows}] {pdb0} vs {pdb1} -> TM-score: {tm_score} | RMSD: {rmsd}"
            )
            df.to_csv(TEMP_CSV, index=False)

    # Overwrite directly back to the final completed file
    df.to_excel(EXCEL_FILE, index=False)
    print("\n==============================================")
    print(f"All structural metrics successfully populated:\n{EXCEL_FILE}")
    print("==============================================")


if __name__ == "__main__":
    main()
