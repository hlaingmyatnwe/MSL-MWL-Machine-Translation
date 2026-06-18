# Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction

This repository contains the source code, training scripts, configuration files, and evaluation procedures used in the paper:

**Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction**

## Data Availability

Due to data collection and usage restrictions, some resources used in this study cannot be publicly redistributed.


To support reproducibility, this repository provides:

- Training and evaluation scripts
- Model configurations and hyperparameters
- Data preprocessing procedures
- Error-correction data generation scripts
- A representative sample of the MSL–MWL corpus (300 sentence pairs) is provided for demonstration and reproducibility purposes
- The full MSL–MWL corpus used in the study contains 3,136 sentence pairs and is not publicly redistributed due to data usage restrictions.


Certain third-party resources, including the myPOS corpus, are not redistributed and should be obtained from their original sources.

## Repository Structure

```text
configs/
├── mt5_config.yaml
└── mbart_config.yaml

data/
├── sample/
│   ├── test.msl
│   ├── test.mwl
│   ├── train.msl
│   └── train.mwl
├── segmentation/
│   ├── syllable_segment.sh
│   ├── bpe_segment.sh
│   └── train_sentencepiece.sh
└── add_noise.py


mbart/
├── msl-mwl/
│   ├── preprocess-msl-mwl.sh
│   ├── finetune-msl-mwl.sh
│   └── generate-msl-mwl.sh
├── mwl-msl/
│   ├── preprocess-mwl-msl.sh
│   ├── finetune-mwl-msl.sh
│   └── generate-mwl-msl.sh
└── spm_encode.sh


mt5/
├── baseline_train.py
├── eval.py
├── prep_data.py
└── transfer_train.py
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

> The transfer-learning experiments require an external ASL-English parent checkpoint, which is not redistributed in this repository.
>
> *The parent models were trained using the English–ASL Gloss Parallel Corpus 2012 (ASLG-PC12), which is available for replication purposes on Kaggle at:* [ASLG-PC12 Dataset on Kaggle](https://www.kaggle.com/datasets/thedevastator/unlock-the-power-of-english-asl-with-aslg-pc12-c)
> 
```bash
python mt5/transfer_train.py
python mt5/eval.py
```

### mBART-50

#### Gloss-to-Text (MSL -> MWL):

1. Apply SentencePiece segmentation:
   
> The SentencePiece model used in the experiments was trained on the myPOS corpus and is not redistributed in this repository.
>
> Users may train their own SentencePiece model or obtain the [myPOS corpus](https://github.com/ye-kyaw-thu/myPOS).
> 
```bash
bash mbart/spm_encode.sh
```

2. Preprocess data:

```bash
bash mbart/msl-mwl/preprocess-msl-mwl.sh
```

3. Fine-tune:

```bash
bash mbart/msl-mwl/finetune-msl-mwl.sh
```

4. Generate translations:

```bash
bash mbart/msl-mwl/generate-msl-mwl.sh
```


#### Text-to-Gloss (MWL -> MSL):
1. Apply SentencePiece segmentation:

```bash
bash mbart/spm_encode.sh
```

2. Preprocess data:

```bash
bash mbart/mwl-msl/preprocess-mwl-msl.sh
```

3. Fine-tune:

```bash
bash mbart/mwl-msl/finetune-mwl-msl.sh
```

4. Generate translations:

```bash
bash mbart/mwl-msl/generate-mwl-msl.sh
```


### To generate synthetic noisy data for the Grammatical Error Correction (GEC) module:

```bash
python data/add_noise.py data/sample/train.mwl --delete_probability 0.1 > delete_noise.txt

python data/add_noise.py data/sample/train.mwl --permutation_range 3 > order_noise.txt
```


## Additional Experimental Settings

To support reproducibility, executable wrapper scripts for Syllable, BPE, and SentencePiece segmentation are included in this repository.
The paper reports additional segmentation experiments (Word, Syllable, BPE, and SentencePiece). 
To support the full replication of these baseline settings, we provide the automation wrapper scripts under `data/segmentation/`. 


Once you have installed the respective external tools (`sylbreak`, `subword-nmt`, or `sentencepiece`), you can easily execute the preprocessing pipeline using our provided files:

### 1. Syllable Segmentation (Requires Dr. Ye Kyaw Thu's sylbreak.pl)
> Place the external [sylbreak.pl](https://github.com/ye-kyaw-thu/sylbreak)  script in your working directory and execute:

```bash
# Usage: bash data/segmentation/syllable_segment.sh <input_file> <output_file>
bash data/segmentation/syllable_segment.sh data/sample/train.mwl train.syl.txt
```

### 2. Byte-Pair Encoding (BPE) Segmentation (Requires [subword-nmt](https://github.com/rsennrich/subword-nmt))
> *Note: The BPE model is learned from the myPOS corpus using the subword-nmt toolkit and then applied to the MT datasets.*
> 
```bash
# Usage: bash data/segmentation/bpe_segment.sh <myPOS_corpus> <input_file> <output_file>
bash data/segmentation/bpe_segment.sh myPos.txt data/sample/train.mwl train.bpe.txt
```

### 3. SentencePiece Segmentation (Requires [google/sentencepiece](https://github.com/google/sentencepiece))
> *Note: The SentencePiece model is trained on the myPOS corpus and is then used to segment the MT training and test data.*
> 
```bash
# Usage: bash data/segmentation/train_sentencepiece.sh <myPOS_corpus> <input_file> <output_file>
bash data/segmentation/train_sentencepiece.sh myPos.txt data/sample/train.mwl train.spm.txt
```

### 4. Word Segmentation
*Note: The Word Segmentation setting utilizes the gold-standard tokens directly extracted from the manually word-segmented myPOS corpus. Therefore, no additional segmentation script is required.*

## Acknowledgements

The authors would like to thank the participating schools, deaf communities, sign language users, and data collection team members who contributed to the development of the MSL–MWL corpus.

We are also grateful to Dr. Ye Kyaw Thu for his guidance and support throughout the corpus development process.

## References

- mT5: https://huggingface.co/google/mt5-base
- mBART-50: https://huggingface.co/facebook/mbart-large-50
- ASLG-PC12 Dataset (Kaggle Mirror): https://www.kaggle.com/datasets/thedevastator/unlock-the-power-of-english-asl-with-aslg-pc12-c
- fairseq: https://github.com/facebookresearch/fairseq
- myPOS Corpus: https://github.com/ye-kyaw-thu/myPOS
- sylbreak: https://github.com/ye-kyaw-thu/sylbreak
- subword-nmt: https://github.com/rsennrich/subword-nmt
- SentencePiece: https://github.com/google/sentencepiece

  
## Citation

If you use this repository, please cite:

```bibtex
@misc{msl_mwl_translation,
  title={Enhancing Myanmar Sign Language Translation Through Transfer Learning, Self-Training, and Error Correction},
  author={Hlaing Myat Nwe and Kiyoaki Shirai and Natthawut Kertkeidkachorn and Ye Kyaw Thu and Thanaruk Theeramunkong and Thepchai Supnithi},
  year={2026},
  note={Under review}
}
```

## License

This repository is provided for academic and research purposes.

For commercial use of the dataset, please contact the authors.
