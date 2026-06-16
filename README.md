# Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction

This repository contains the configuration profiles, dataset benchmarks, and implementation scripts utilized in our paper: 
*"Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction"* (Manuscript ID: TALLIP-26-0346).

While certain third-party components (such as the `myPOS` corpus) cannot be distributed due to external licensing boundaries, this repository provides our complete operational code pipeline alongside our primary anonymized translation benchmarks (`msl.txt` and `mwl.txt`) to ensure full structural reproducibility.

## Repository Structure

- `configs/`: Standardized YAML execution profiles containing hyperparameter variations matching Section 4.2.
- `data/`: Core data assets directory containing architecture execution files:
  - `data/msl-mwl/`: Anonymized primary evaluation translation data pairs (`msl.txt` and `mwl.txt`).
  - `data/add_noise.py`: Automated text perturbation generator (Word Deletion / Word-Order Change) for Grammatical Error Correction (GEC) model data engineering.
  - `data/self_train_filter.py`: Log-likelihood confidence-based selection algorithm to rank and filter synthetic self-training data outputs.
- `mt5/`: Implementations for the mT5-based machine translation baseline, transfer learning configurations, and token evaluation loops.
- `mbart/`: Structured fairseq execution modules partitioned into dedicated directional subdirectories:
  - `mbart/msl-mwl/`: Execution scripts for Gloss-to-Text translation tasks.
  - `mbart/mwl-msl/`: Execution scripts for Text-to-Gloss translation tasks.

## Requirements

To initialize the environment framework, setup your execution pipeline via:
```bash
pip install -r requirements.txt
