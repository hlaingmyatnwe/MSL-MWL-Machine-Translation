# Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction

This repository contains the implementation used in the paper:

"Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction"

## Repository Structure

* mt5/: Scripts for mT5-based translation models
* mbart/: Scripts for mBART-50-based translation models
* configs/: Hyperparameter configurations
* data/: Dataset description

## Requirements

```bash
pip install -r requirements.txt
```

## mT5 Training

```bash
python mt5/prep_data.py
python mt5/train.py
python mt5/eval.py
```

## mBART-50 Training

```bash
bash mbart/preprocess-msl-mwl.sh
bash mbart/finetune-msl-mwl.sh
bash mbart/generate-mwl-msl.sh
```

## Dataset

The MSL-MWL corpus cannot currently be released due to data usage restrictions.

## Citation

If you use this repository, please cite:

