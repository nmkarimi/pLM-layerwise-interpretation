from concurrent.futures import ThreadPoolExecutor, as_completed
import os
import time
import pandas as pd
import requests

# Path to the input file and PDB storage directory
INPUT_EXCEL = "/home/user-128/Documents/karimi/my_results/homstrad_16col_input_ready.xlsx"
PDB_DIR = "/home/user-128/Documents/karimi/pdb_files"
os.makedirs(PDB_DIR, exist_ok=True)

# 1. Extract all unique PDB identifiers from entry_id_0 and entry_id_1 columns
df = pd.read_excel(INPUT_EXCEL)
pdbs_0 = set(df["entry_id_0"].dropna().astype(str).str.upper())
pdbs_1 = set(df["entry_id_1"].dropna().astype(str).str.upper())
unique_pdbs = sorted(list(pdbs_0.union(pdbs_1)))

print(f"Total unique PDB identifiers: {len(unique_pdbs)}")


def download_single_pdb(pdb_id):
  pdb_path = os.path.join(PDB_DIR, f"{pdb_id}.pdb")

  # Do not download again if already downloaded
  if os.path.exists(pdb_path) and os.path.getsize(pdb_path) > 0:
    return pdb_id, True, "Already exists"

  url = f"https://files.rcsb.org/download/{pdb_id}.pdb"
  for attempt in range(3):
    try:
      resp = requests.get(url, timeout=15)
      if resp.status_code == 200 and len(resp.text) > 100:
        with open(pdb_path, "w", encoding="utf-8") as f:
          f.write(resp.text)
        return pdb_id, True, "Downloaded"
      elif resp.status_code == 404:
        return pdb_id, False, "404 Not Found"
    except Exception as e:
      time.sleep(1)

  return pdb_id, False, "Download error"


# 2. Parallel download with 10 threads
successful = 0
failed = []

print("Starting PDB file downloads...")
with ThreadPoolExecutor(max_workers=10) as executor:
  futures = {
      executor.submit(download_single_pdb, pdb): pdb for pdb in unique_pdbs
  }

  done_count = 0
  for future in as_completed(futures):
    pdb_id, success, status = future.result()
    done_count += 1
    if success:
      successful += 1
    else:
      failed.append((pdb_id, status))

    if done_count % 100 == 0 or done_count == len(unique_pdbs):
      print(
          f"Progress: [{done_count}/{len(unique_pdbs)}] Downloaded (Successful:"
          f" {successful}, Failed: {len(failed)})"
      )

print("\n==============================================")
print(f"Download finished! {successful} files are ready.")
if failed:
  print(f"Number of failed cases: {len(failed)}")
  print("Sample failed cases:", failed[:5])
print("==============================================")
