# Representation Extraction and Semantic Color Alignment

This directory contains the core methodology implementation for sequence representation extraction and color-based structural alignment. These scripts are data-agnostic and apply identically to both RCSB and HOMSTRAD datasets.

## Workflow Overview

The methodology consists of two primary stages:

1. `extract embeding.py` extracts per-residue representations across transformer layers from pre-trained protein language models (pLMs).
2. `extract semantic color.py` performs semantic color assignment, color-based sequence alignment, and threshold optimization.

## 1. Representation Extraction

The representation extraction script extracts residue-level representations across layers from pre-trained protein language models. While the default configuration is illustrated with ProtT5, the pipeline readily supports all four models evaluated in this study:
- **ESM-2**
- **ProtT5**
- **ProstT5**
- **ProtBERT**

Users can configure the script to load any of these pLMs to generate layer-wise representations for downstream analysis.

## 2. Semantic Color Assignment and Alignment

The semantic color script maps residue representations to perceptual colors and performs color-based sequence alignment. 

It includes an automated Bayesian optimization step to identify optimal alignment thresholds. Users can configure the objective function of the optimizer based on their target structural metric:
- **TM-score** (maximizing correlation with global fold similarity)
- **RMSD** (optimizing agreement with coordinate deviation)

The resulting alignment scores can thus be directly evaluated against the chosen structural ground truth.

## Applicability

The same scripts are used with data prepared from both RCSB and HOMSTRAD. Dataset-specific preparation is documented separately in the corresponding dataset directories.
