# RCSB PDB Data Retrieval and Filtering Pipeline

This directory contains the scripts for programmatically retrieving, filtering, and aligning protein pairs from the Protein Data Bank (PDB) via the RCSB REST API, corresponding to the dataset construction described in the paper.

## Dataset Methodology

In this study, protein entries were programmatically retrieved from the Protein Data Bank (PDB) via the RCSB REST API. Data retrieval was implemented in Python using the `rcsbsearchapi` library to ensure full reproducibility. For each reference protein sequence, the RCSB SequenceQuery service was used to identify similar polymer entities with a sequence identity cutoff of 0.7. The resulting polymer entity identifiers were then used to retrieve the corresponding sequences and chain metadata from the RCSB Data API:
`https://data.rcsb.org/rest/v1/core/polymer_entity/{entry_id}/{entity_id}`

Only proteins with valid protein chain sequences shorter than 1000 residues were retained. All unique proteins obtained from this process were then combined pairwise in an all-against-all manner and randomly shuffled to avoid ordering bias. Structural similarity between protein pairs was subsequently obtained using the RCSB Smith–Waterman 3D structural alignment service:
`https://alignment.rcsb.org/api/v1/structures/submit`

For each structural alignment request submitted to the RCSB Smith–Waterman 3D service, the gap-opening and gap-extension penalties of the underlying Smith–Waterman algorithm were set to 8 and 1, respectively. Alignment jobs were monitored until completion, and the resulting structural similarity metrics—including RMSD and sequence similarity—were extracted from the returned JSON responses. Protein pairs were retained only if they satisfied the following criteria:

1. **Sequence similarity > 70%**
2. **RMSD > 3 Å**
3. **Non-identical sequences ($S_1 \neq S_2$)**
4. **Sequence length < 1000 residues**

These criteria follow the findings reported in Article [11], which indicate that when two protein sequences are highly similar, sequence-based structural alignment methods (such as Smith–Waterman 3D) yield more accurate alignments. Applying these filters resulted in **1,133 unique protein pairs**, which constitute the dataset used in all experiments.

The complete dataset, including PDB codes, sequences, and structural metrics, along with complementary analyses on the HOMSTRAD benchmark, are detailed in the Supplementary Materials and this repository.
