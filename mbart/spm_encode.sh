#!/bin/bash

#hlaing 23/10/2024

MODEL= ./sentencepiece-model/mypos-senPiece.model

spm_encode --model=${MODEL} < ./data/train.mwl >./data/spm_data/train.spm.mwl
spm_encode --model=${MODEL} < ./data/train.msl >./data/spm_data/train.spm.msl
spm_encode --model=${MODEL} < ./data/test.mwl >./data/spm_data/test.spm.mwl
spm_encode --model=${MODEL} < ./data/test.msl >./data/spm_data/test.spm.msl
