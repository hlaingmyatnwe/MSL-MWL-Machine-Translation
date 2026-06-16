#!/bin/bash

#hlaing 23/10/2024

MODEL=./sentencepiece-model/mypos-senPiece.model

spm_encode --model=${MODEL} < ./data/sample/train.mwl >./data/sample/spm_data/train.spm.mwl
spm_encode --model=${MODEL} < ./data/sample/train.msl >./data/sample/spm_data/train.spm.msl
spm_encode --model=${MODEL} < ./data/sample/test.mwl >./data/sample/spm_data/test.spm.mwl
spm_encode --model=${MODEL} < ./data/sample/test.msl >./data/sample/spm_data/test.spm.msl
