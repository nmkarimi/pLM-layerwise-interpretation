# Layer-wise Topological Interpretation of Protein Language Models through Semantic Visualization

This repository contains the core implementation scripts, pipelines, and visual examples associated with our study on layer-wise protein language model (pLM) representations and semantic visualization.



## 🔬 Overview & Contributions

The study has two complementary components:

<div align="justify">

1. **Layer-wise Diagnostic & Interpretability Advisor:** 
We propose an interpretable framework to systematically probe intermediate transformer layers across modern protein language models (ESM-2, ProtT5, ProtBERT and ProstT5). As a representative use case, we evaluate challenging protein pairs exhibiting high sequence similarity yet low structural similarity (structural divergence). This setup enables us to diagnose and visualize how internal representations balance sequence fidelity versus 3D structural preservation across layers—identifying which layers capture sequence-dominant information, which capture structural features, and which achieve an optimal trade-off between both. This framework is designed as an interpretive and diagnostic aid, not as a general-purpose alignment benchmark or black-box predictor.

2. **Semantic Coloring & Visualization Framework:** 
We propose a structure-informed visualization paradigm that translates high-dimensional per-residue embeddings into perceptual CIELAB colors through a three-stage pipeline:
<ul>
  <li><b>Fuzzy Clustering:</b> Grouping per-residue embeddings into latent clusters using Fuzzy C-Means.</li>
  <li><b>Cluster-Center Optimization:</b> Mapping and optimizing only the cluster centroids into the CIELAB color space via NSGA-III multi-objective optimization to guarantee maximal perceptual contrast and rank-order distance preservation.</li>
  <li><b>Color Propagation:</b> Calculating the continuous color of every individual residue as a weighted combination of cluster centroid colors, driven by its fuzzy membership degrees.</li>
</ul>
This enables intuitive, residue-level colored visualization to effectively inspect and interpret the internal representations of protein language models.

</div>



## 🎨 Semantic Coloring Pipeline

The end-to-end framework mapping layer embeddings into optimized perceptual color palettes:

<p align="center">
  <img src="pipeline.png" alt="Semantic Coloring Pipeline" width="850"/>
</p>
<div align="justify">
The semantic coloring pipeline consists of three main stages: (1) <b>Clustering:</b> Application of fuzzy clustering on embedding vectors to identify latent structures; (2) <b>Coloring:</b> Optimization of cluster centers in the CIELAB color space, constrained by rank-order preservation and visual contrast requirements; and (3) <b>Color Propagation:</b> Final assignment of color values to all data points based on their respective membership degrees to the optimized clusters.
</div>


<div align="justify">

## 📊 Layer-wise Network Visualizations

The following network visualizations display the residue-level graphs derived from ProtT5 attention matrices across five representative model layers (<b>Layers 3, 12, 16, 20, and 24</b>) for the <b>6A0W</b> protein sequence. 

In these graphs:
<ul>
  <li><b>Nodes</b> represent individual amino acid residues.</li>
  <li><b>Edges</b> denote contextual associations, where edge weights correspond directly to the attention weights between residue pairs in the ProtT5 model.</li>
  <li><b>Node colors</b> indicate embedding-based semantic clusters.</li>
  <li><b>Node sizes</b> reflect betweenness centrality.</li>
</ul>
These visualizations effectively illustrate how the internal network topology and connectivity evolve across the model's depth.

</div>

### Layer 3
<p align="center">
  <img src="layer_03.png" alt="Network visualization at Layer 3" width="700">
</p>

### Layer 12
<p align="center">
  <img src="layer_12.png" alt="Network visualization at Layer 12" width="700">
</p>

### Layer 16
<p align="center">
  <img src="layer_16.png" alt="Network visualization at Layer 16" width="700">
</p>

### Layer 20
<p align="center">
  <img src="layer_20.png" alt="Network visualization at Layer 20" width="700">
</p>

### Layer 24
<p align="center">
  <img src="layer_24.png" alt="Network visualization at Layer 24" width="700">
</p>
<div align="justify">
<b>Residue-level graph visualization of ProtT5 attention across representative layers for the 6A0W sequence.</b> Weighted residue-level graphs were derived from ProtT5 attention matrices. Nodes correspond to residues; edges represent attention-derived contextual associations; edge thickness is proportional to attention weight; node colors indicate embedding-based clusters; and node size reflects betweenness centrality. The observed topology changes across layers: Layer 3 is dominated by mostly local connectivity; Layers 12 and 16 show increased centralization and hub formation; and Layers 20 and 24 display more modular organization, with bridge residues connecting separate clusters. These patterns suggest that ProtT5 progressively reorganizes residue-level information from local contextual dependencies toward a more globally structured representation.
</div>


## 📂 Repository Structure

```text
pLM-layerwise-interpretation/
│
├── data/                                 # Datasets used in the study
│   ├── homstrad/                         # HOMSTRAD benchmark raw & split files (.tar.gz, .xlsx)
│   └── RCSB/                             # Filtered RCSB structural alignment dataset (.xlsx)
│
├── homstrad/                             # HOMSTRAD data processing pipeline
│   ├── code_read_input.py                # Inspects parsed alignment structures (.malf)
│   ├── generate_homstrad.py              # Parses .malf files into metadata tables
│   ├── Download_PDB.py                   # Multi-threaded PDB coordinate retrieval
│   ├── TMalign.cpp                       # C++ source code for TM-align
│   ├── RMSDTMSCORE.py                    # TM-score and RMSD ground-truth calculation
│   ├── TrainTest.py                      # Train/test splitting script
│   └── README.md                         # HOMSTRAD pipeline workflow & execution guide
│
├── rcsb/                                 # RCSB PDB data extraction pipeline
│   ├── get data from RCSB.py             # Sequence querying & Smith-Waterman 3D alignment
│   ├── filter after get data from RCSB.py# Post-filtering (similarity > 70%, RMSD > 3 Å)
│   └── README.md                         # RCSB API retrieval details & filtering criteria
│
├── model/                                # Core methodology & layer-wise analysis
│   ├── extract embeding.py               # Layer-wise embedding extraction across pLMs
│   ├── extract semantic color.py         # Semantic color mapping & Bayesian Optimization (TM/RMSD)
│   └── README.md                         # Detailed guide for model evaluation & hyperparameter tuning
│
└── README.md                             # Project overview, benchmark results & visualizations


```text



## 📋 Citation

If you use this code or findings in your research, please cite our paper:

> [Add full citation details here once available]
