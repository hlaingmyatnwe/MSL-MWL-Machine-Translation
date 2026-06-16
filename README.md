# Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction

This repository contains the source code, training scripts, configuration files, and evaluation procedures used in the paper:

**Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction**

## Data Availability

Due to data collection and usage restrictions, some resources used in this study cannot be publicly redistributed.


To support reproducibility, this repository provides:

- Training and evaluation scripts
- Model configurations and hyperparameters
- Data preprocessing procedures
- Self-training and error-correction scripts
- The MSL–MWL parallel corpus used in our experiments (3,136 sentence pairs)

Certain third-party resources, including the myPOS corpus, are not redistributed and should be obtained from their original sources.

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
├── baseline_train.py
├── eval.py
├── prep_data.py
└── transfer_train.py

mbart/
├── msl-mwl/
│   ├── preprocess-msl-mwl.sh
│   ├── finetune-msl-mwl.sh
│   └── generate-msl-mwl.sh
├── mwl-msl/
│   ├── preprocess-mwl-msl.sh
│   ├── finetune-mwl-msl.sh
└── └── generate-mwl-msl.sh
```


## Requirements

Install dependencies:

```bash
pip install -r requirements.txt
```

## Reproducing the Experiments
### mT5

Prepare data:

```bash
python mt5/prep_data.py
```

Baseline Model: Fine-tuning directly from google/mt5-base:

```bash
python mt5/baseline_train.py
python mt5/eval.py
```

Transfer Learning Model: Fine-tuning initialized from the ASL-English parent checkpoint:

```bash
python mt5/transfer_train.py
python mt5/eval.py
```

### mBART-50

Preprocess data:

```
bash mbart/preprocess-msl-mwl.sh
````

Fine-tune:

```
bash mbart/finetune-msl-mwl.sh
```

Generate translations:

```
bash mbart/generate-msl-mwl.sh
```

## Citation

If you use this repository, please cite:

@misc{msl_mwl_translation,

  title={Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction},
  
  author={Authors},
  
  note={Under review}
}

## License

For research purposes only.
