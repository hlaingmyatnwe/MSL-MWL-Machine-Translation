# Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction

This repository contains the configuration profiles, implementation scripts, and anonymized data benchmarks utilized in our paper:  
*"Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction"* (Manuscript ID: TALLIP-26-0346).

Due to licensing boundaries of third-party datasets (such as the `myPOS` corpus), certain raw monolingual inputs cannot be distributed. However, this repository provides all core source frameworks, automated noise perturbation scripts, confidence filtering parameters, and our primary parallel evaluation benchmarks (`msl.txt` / `mwl.txt`) required to replicate our complete methodology.

## Repository Structure

- `mt5/`: Implementations for the mT5-based machine translation baseline, transfer learning configurations, and evaluation loops.
- `mbart/`: Structured fairseq execution subdirectories split by translation task pathways:
  - `mbart/msl-mwl/`: Script routines mapping Gloss-to-Text translation.
  - `mbart/mwl-msl/`: Script routines mapping Text-to-Gloss translation.
- `configs/`: Standardized YAML runtime environments containing Section 4.2 parameters.
- `data/msl-mwl/`: Anonymized parallel verification assets (`msl.txt` and `mwl.txt`).
- `add_noise.py`: Automated word deletion and permutations generator for GEC model engineering.
- `self_train_filter.py`: Log-likelihood confidence-based data ranker for self-training dataset optimization.

## Requirements

To initialize the virtual environment layout, execute the setup routine:
```bash
pip install -r requirements.txt
