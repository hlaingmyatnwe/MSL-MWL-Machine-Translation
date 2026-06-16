# Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction

This repository contains the source code, training scripts, configuration files, and evaluation procedures used in the paper:

**Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction**

## Data Availability

Due to data collection and usage restrictions, some resources used in this study cannot be publicly redistributed.

The MSL–MWL parallel corpus collected for this study is included in this repository. However, several third-party resources used during preprocessing and transfer learning experiments cannot be redistributed.

To support reproducibility, this repository provides:

- Training and evaluation scripts
- Model configurations and hyperparameters
- Data preprocessing procedures
- Self-training and error-correction scripts
- The MSL–MWL parallel corpus (3,136 sentence pairs) used for model training and evaluation, including the train and test splits described in the paper

Certain third-party resources, including the myPOS corpus, are not redistributed and should be obtained from their original sources.

## Repository Structure

```text
configs/
├── mt5_config.yaml
└── mbart_config.yaml

data/
├── msl-mwl/
│   ├── test.msl
│   ├── test.mwl
│   ├── train.msl
│   └── train.mwl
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
│   └── generate-mwl-msl.sh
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

Gloss-to-Text (MSL -> MWL):
```
bash mbart/msl-mwl/preprocess-msl-mwl.sh
bash mbart/msl-mwl/finetune-msl-mwl.sh
bash mbart/msl-mwl/generate-msl-mwl.sh
````

Text-to-Gloss (MWL -> MSL):
```
bash mbart/mwl-msl/preprocess-mwl-msl.sh
bash mbart/mwl-msl/finetune-mwl-msl.sh
bash mbart/mwl-msl/generate-mwl-msl.sh
````

### Self-Training & Error Correction

To run the log-likelihood confidence filtering for self-training:

```bash
python data/self_train_filter.py
```


To generate synthetic noisy data for the Grammatical Error Correction (GEC) module:

```bash
python data/add_noise.py data/msl-mwl/mwl.train --delete_probability 0.1 > delete_noise.txt

python data/add_noise.py data/msl-mwl/mwl.train --permutation_range 3 > order_noise.txt
```


## Additional Experimental Settings

The paper reports additional segmentation experiments (Word, Syllable, BPE, and SentencePiece).

The segmentation procedures were implemented using existing Myanmar NLP tools and preprocessing scripts available during the project period.

The primary machine translation training and evaluation pipeline used in the final experiments is provided in this repository.

Some preprocessing utilities used during the initial exploratory experiments are not included because they depend on external Myanmar NLP toolkits.

Researchers can reproduce the reported results using the provided corpus, training scripts, configuration files, and preprocessing procedures.

## References

### mT5
- https://huggingface.co/google/mt5-base

### mBART-50
- https://huggingface.co/facebook/mbart-large-50

### fairseq
- https://github.com/facebookresearch/fairseq

### myPOS Corpus
- https://github.com/ye-kyaw-thu/myPOS

### Syllable Segmentation tool: sylbreak
- https://github.com/ye-kyaw-thu/sylbreak

### Subword Neural Machine Translation: subword-nmt
- https://github.com/rsennrich/subword-nmt

### SentencePiece library
- https://github.com/google/sentencepiece

## Citation

If you use this repository, please cite:

```bibtex
@misc{msl_mwl_translation,
  title={Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction},
  author={Hlaing Myat Nwe, Kiyoaki Shirai, Natthawut Kertkeidkachorn, Ye Kyaw Thu, Thanaruk Theeramunkong, Thepchai Supnithi},
  year={2026}
}
```

## License

This repository is released for academic and research purposes only.

The MSL–MWL dataset is provided solely for research and educational use.

Commercial use is prohibited without permission from the authors.
