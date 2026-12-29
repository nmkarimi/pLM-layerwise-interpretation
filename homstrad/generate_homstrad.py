from itertools import combinations
import glob
import os
import re
import pandas as pd

# ============================================================
# Paths
# ============================================================

MALF_DIR = "/home/user-128/Documents/karimi/extracted_homstrad"
OUTPUT_DIR = "/home/user-128/Documents/karimi/my_results"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# New output Excel file with 16 columns (created from scratch)
INPUT_EXCEL = os.path.join(OUTPUT_DIR, "homstrad_16col_input_ready.xlsx")

# Log for excluded files and multi-chain pairs
LOG_EXCLUDED = os.path.join(OUTPUT_DIR, "excluded_multichain_input.csv")

# Exact order of 16 columns (first column: family)
COLUMNS = [
    "family",
    "entry_id_0",
    "asym_id_0",
    "beg_seq_id_0",
    "end_seq_id_0",
    "entry_id_1",
    "asym_id_1",
    "beg_seq_id_1",
    "end_seq_id_1",
    "sequence1",
    "sequence2",
    "similarity_score",
    "TM_score",
    "sequence_identity",
    "RMSD",
    "sequence_similarity",
]


# ============================================================
# MALF Files Parser
# ============================================================


def parse_malf_fixed(file_path):
  with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
    lines = f.read().splitlines()

  members_meta = {}
  datadict = {}

  # Step 1: Extract metadata from headers
  for line in lines:
    if line.startswith("Percentage identities:"):
      break

    match = re.search(r"\[\s*\d+\]\s+(\S+)\s+(structureX:[^:]*:.*)", line)

    if match:
      code_name = match.group(1)
      struct_info = match.group(2)
      parts = struct_info.split(":")

      if len(parts) >= 6:
        pdb_id = parts[1].strip()[:4].upper()
        beg_res = parts[2].strip() or "1"
        beg_chain = parts[3].strip() or "A"
        end_res = parts[4].strip() or "9999"
        end_chain = parts[5].strip() or beg_chain

        members_meta[code_name] = {
            "pdb_id": pdb_id,
            "beg_res": beg_res,
            "beg_chain": beg_chain,
            "end_res": end_res,
            "end_chain": end_chain,
            "is_multichain": (beg_chain != end_chain),
        }
        datadict[code_name] = ""

  # Step 2: Extract sequences
  valid_codes = set(members_meta.keys())
  for line in lines:
    if line.startswith("Percentage identities:"):
      break

    if line.startswith("=") or line.startswith("-") or line.strip().isdigit():
      continue

    parts = line.split()
    if len(parts) >= 2 and parts[0] in valid_codes:
      code = parts[0]
      seq_part = "".join(parts[1:]).replace(".", "").replace("/", "")
      datadict[code] += seq_part

  for code in datadict:
    datadict[code] = datadict[code].replace("*", "")

  return members_meta, datadict


# ============================================================
# Build New Input File
# ============================================================


def build_input_file():
  malf_files = sorted(
      glob.glob(os.path.join(MALF_DIR, "**", "*.malf"), recursive=True)
  )

  print(f"Total MALF files found: {len(malf_files)}")

  if not malf_files:
    raise FileNotFoundError(f"No MALF files found in the path:\n{MALF_DIR}")

  all_rows = []
  excluded_rows = []
  processed_files = 0

  for idx, file_path in enumerate(malf_files, start=1):
    file_name = os.path.basename(file_path)
    # Family name without .malf extension
    family_name = os.path.splitext(file_name)[0]

    try:
      members_meta, datadict = parse_malf_fixed(file_path)
    except Exception as exc:
      print(f"⚠️ Error reading file {file_name}: {exc}")
      continue

    keys = [code for code in members_meta.keys() if len(datadict.get(code, "")) > 0]

    if len(keys) < 2:
      continue

    processed_files += 1

    for code1, code2 in combinations(keys, 2):
      meta1 = members_meta[code1]
      meta2 = members_meta[code2]

      # Exclude multi-chain members
      if meta1["is_multichain"] or meta2["is_multichain"]:
        excluded_rows.append({
            "family": family_name,
            "code1": code1,
            "chain1": f"{meta1['beg_chain']}->{meta1['end_chain']}",
            "code2": code2,
            "chain2": f"{meta2['beg_chain']}->{meta2['end_chain']}",
        })
        continue

      raw_seq1 = datadict[code1].replace("-", "")
      raw_seq2 = datadict[code2].replace("-", "")

      all_rows.append({
          "family": family_name,
          "entry_id_0": meta1["pdb_id"],
          "asym_id_0": meta1["beg_chain"],
          "beg_seq_id_0": meta1["beg_res"],
          "end_seq_id_0": meta1["end_res"],
          "entry_id_1": meta2["pdb_id"],
          "asym_id_1": meta2["beg_chain"],
          "beg_seq_id_1": meta2["beg_res"],
          "end_seq_id_1": meta2["end_res"],
          "sequence1": raw_seq1,
          "sequence2": raw_seq2,
          "similarity_score": None,
          "TM_score": None,
          "sequence_identity": None,
          "RMSD": None,
          "sequence_similarity": None,
      })

    if idx % 25 == 0 or idx == len(malf_files):
      print(f"[{idx}/{len(malf_files)}] files processed...")

  df = pd.DataFrame(all_rows, columns=COLUMNS)

  # Convert index columns to numeric
  for col in [
      "beg_seq_id_0",
      "end_seq_id_0",
      "beg_seq_id_1",
      "end_seq_id_1",
  ]:
    df[col] = pd.to_numeric(df[col], errors="ignore")

  df.to_excel(INPUT_EXCEL, index=False)

  excluded_df = pd.DataFrame(excluded_rows)
  excluded_df.to_csv(LOG_EXCLUDED, index=False, encoding="utf-8-sig")

  print("\n==============================================")
  print("16-column input file with Family column successfully built!")
  print("==============================================")
  print(f"Number of valid pairs: {len(df)}")
  print(f"Save path: {INPUT_EXCEL}")


if __name__ == "__main__":
  build_input_file()
