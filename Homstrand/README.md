# HOMSTRAD Dataset

This directory contains the homologous protein structure data derived from the HOMSTRAD database, including raw alignment files and processed pair subsets.

## Files
- `HomstradMalfFiles.tar_.gz`: Raw MALF alignment files directly downloaded from HOMSTRAD.
- `homstrad_16col_completed.xlsx`: Complete dataset containing 8,448 protein pairs across 984 families with sequence identities, sequence similarities, TM-scores, and RMSD metrics.
- `train_pairs.xlsx`: Training subset (398 pairs, 72 families) filtered with sequence similarity < 0.48 and TM-score >= 0.75, ensuring strict zero data leakage.
- `test_pairs.xlsx`: Independent test subset (100 pairs, 11 families) with no family overlap with the training set.
