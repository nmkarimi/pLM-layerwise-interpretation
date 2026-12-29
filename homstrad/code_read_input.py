import glob
import os
import re
import tarfile

# 1. Set paths on the local server
base_dir = "/home/user-128/Documents/karimi"
extract_path = os.path.join(base_dir, "extracted_homstrad")

# Automatically search for the archive file in the specified directory
target_file = None
if os.path.exists(base_dir):
  files = os.listdir(base_dir)
  print(f"Files available in directory: {files}")
  for f in files:
    if "HomstradMalfFiles" in f and (f.endswith(".tar.gz") or f.endswith(".tar")):
      target_file = os.path.join(base_dir, f)
      break

if not target_file:
  # Try the exact extension directly if needed
  possible_path = os.path.join(base_dir, "HomstradMalfFiles.tar.gz")
  if os.path.exists(possible_path):
    target_file = possible_path
  else:
    raise FileNotFoundError(
        f"The HomstradMalfFiles archive was not found in {base_dir}!"
    )

print(f"\n✅ Target file successfully identified: {target_file}")

# 2. Extract the archive into the local directory
os.makedirs(extract_path, exist_ok=True)
print("Extracting...")
with tarfile.open(target_file, mode="r:*") as tar:
  tar.extractall(path=extract_path)
print(f"✅ Extraction completed successfully into '{extract_path}'.")

# 3. Count .malf files and multi-chain members
malf_files = glob.glob(
    os.path.join(extract_path, "**", "*.malf"), recursive=True
)
print(f"\n📊 Total extracted .malf files: {len(malf_files)}")

total_members = 0
cross_chain_members = 0
cross_chain_details = []

for fpath in malf_files:
  try:
    with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
      lines = f.read().splitlines()
  except Exception as e:
    print(f"⚠️ Error reading file {fpath}: {e}")
    continue

  for line in lines:
    line_str = line.strip()
    if line_str.startswith("["):
      match = re.search(r"\[\s*\d+\]\s+(\S+)\s+(structureX:[^:]*:.*)", line)
      if match:
        code_name = match.group(1)
        struct_info = match.group(2)
        parts = struct_info.split(":")
        if len(parts) >= 6:
          total_members += 1
          beg_chain = parts[3].strip() or "A"
          end_chain = parts[5].strip() or beg_chain

          if beg_chain != end_chain:
            cross_chain_members += 1
            cross_chain_details.append(
                f"File: {os.path.basename(fpath)} | Code: {code_name} | Chains:"
                f" {beg_chain} -> {end_chain}"
            )

print("\n" + "=" * 45)
print("📌 Final Results:")
print(f"🔹 Total structures registered in headers: {total_members}")
print(f"🔹 Multi-chain structures (challenging): {cross_chain_members}")
if total_members > 0:
  print(
      f"🔹 Percentage of multi-chain cases:"
      f" {(cross_chain_members / total_members) * 100:.2f}%"
  )

if cross_chain_members > 0:
  print(f"\nFirst 10 multi-chain cases examples:")
  for d in cross_chain_details[:10]:
    print("  •", d)
