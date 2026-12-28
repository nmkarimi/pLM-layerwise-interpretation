# HOMSTRAD Processing Pipeline

This directory contains the scripts required to extract, evaluate, and partition protein structural alignments from the HOMSTRAD database.

## Workflow

1. **`generate_homstrad.py`**
   - Parses the HOMSTRAD `.malf` multiple alignment files and compiles initial sequence/structure pairs.

2. **`RMSDTMSCORE.py`**
   - Computes structural metrics (TM-score and RMSD) for the extracted pairs using the `TMalign` tool located in the `tools/` directory.

3. **`TrainTest.py`**
   - Applies strict zero-leakage family-level splitting:
     - Sequence identity threshold: $< 0.48$
     - Structural similarity (TM-score): $> 0.75$
   - Generates the non-overlapping `train_pairs.xlsx` and `test_pairs.xlsx` datasets.
