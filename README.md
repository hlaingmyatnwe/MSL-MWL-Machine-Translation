# Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction

This repository contains the configuration profiles and implementation scripts utilized in our paper:
*"Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction"* (Manuscript ID: TALLIP-26-0346).

Due to data privacy regulations and strict institutional constraints governing the Myanmar Sign Language (MSL) conversational video corpus, the raw parallel dataset cannot be hosted publicly. However, this repository provides all foundational architecture properties, hyperparameters, and custom preprocessing frameworks required to facilitate the complete replication of our methodology.

## Repository Structure

- `mt5/`: Implementations for the mT5-based machine translation and error correction networks.
- `mbart/`: Shell execution structures for the fairseq mBART-50 frameworks.
- `configs/`: Standardized YAML execution properties matching the Section 4.2 specifications.
- `data/`: Abstract summaries and sample data formatting guidelines.

## Requirements

To initialize the environment framework, setup your pipeline via:
```bash
pip install -r requirements.txt
