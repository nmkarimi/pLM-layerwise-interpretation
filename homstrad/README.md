# HOMSTRAD Data Processing Pipeline

This directory contains the preprocessing scripts for extracting, filtering, aligning, and splitting structural data from the HOMSTRAD database.

## Pipeline Workflow

1. **Inspect Inputs:**
   - Optionally run `code_read_input.py` to inspect and verify the parsed alignment structures from `.malf` files.

2. **Generate Metadata Table:**
   - Run `generate_homstrad.py` to parse all `.malf` files from the HOMSTRAD dataset and build the initial metadata table.

3. **Download PDB Structures:**
   - Run `Download_PDB.py` to concurrently fetch the required `.pdb` files from the RCSB PDB database using multi-threading.

4. **Compile TM-align:**
   - Compile the TM-align source code locally using g++: `g++ -O3 -o TMalign TMalign.cpp`

5. **Calculate Structural Metrics:**
   - Run `RMSDTMSCORE.py` to perform structural alignments and calculate TM-score and RMSD metrics for protein pairs.

6. **Train/Test Splitting:**
   - Run `TrainTest.py` to generate the final train and test subsets for downstream model training and evaluation.
