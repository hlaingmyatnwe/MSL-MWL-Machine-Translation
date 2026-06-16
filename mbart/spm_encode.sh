#!/bin/bash

#hlaing 23/10/2024

MODEL=./sentencepiece-model/mypos-senPiece.model

spm_encode --model=${MODEL} < ./data/sample/train.mwl >./data/sample/train.spm.mwl
spm_encode --model=${MODEL} < ./data/sample/train.msl >./data/sample/train.spm.msl
spm_encode --model=${MODEL} < ./data/sample/test.mwl >./data/sample/test.spm.mwl
spm_encode --model=${MODEL} < ./data/sample/test.msl >./data/sample/test.spm.msl
