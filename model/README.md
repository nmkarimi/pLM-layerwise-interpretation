# Representation Extraction and Semantic Color Alignment

This directory contains the core methodology implementation for sequence representation extraction and color-based structural alignment. These scripts are data-agnostic and apply identically to both RCSB and HOMSTRAD datasets.

## Workflow Overview

The methodology consists of two primary stages:

1. `extract embeding.py` extracts per-residue representations from ProtT5.
2. `extract semantic color.py` performs semantic color assignment and color-based sequence alignment.

## 1. Representation Extraction

The embedding extraction script extracts residue-level representations from the ProtT5 protein language model. It prepares protein sequences for model input and saves the resulting representations for downstream analysis.

## 2. Semantic Color Assignment and Alignment

The semantic color script maps residue representations to colors and performs color-based sequence alignment. The resulting alignment scores can then be compared with structural similarity metrics.

## Applicability

The same scripts are used with data prepared from both RCSB and HOMSTRAD. Dataset-specific preparation is documented separately in the corresponding dataset directories.
