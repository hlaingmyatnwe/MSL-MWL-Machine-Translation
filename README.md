# Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction

This repository contains the source code, training scripts, configuration files, and evaluation procedures used in the paper:

**Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction**

## Data Availability

The original MSL–MWL corpus used in this study cannot be publicly released due to data collection and usage restrictions.

To support reproducibility, we provide:

- Training and evaluation scripts
- Model configurations and hyperparameters
- Data preprocessing procedures
- Self-training and error-correction data generation scripts
- A small anonymized sample dataset for demonstration purposes

Researchers interested in the dataset may contact the authors.

## Repository Structure

```text
configs/
├── mt5_config.yaml
└── mbart_config.yaml

data/
├── msl-mwl/
│   ├── msl.txt
│   └── mwl.txt
├── add_noise.py
└── self_train_filter.py

mt5/
├── train.py
├── eval.py
└── prep_data.py

mbart/
├── preprocess-msl-mwl.sh
├── finetune-msl-mwl.sh
└── generate-mwl-msl.sh
