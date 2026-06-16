#!/bin/bash

#hlaing 23/10/2024

#The SentencePiece model used in the experiments is not redistributed.
#Users may train their own SentencePiece model or use an equivalent model before running `spm_encode.sh`.

MODEL=./sentencepiece-model/mypos-senPiece.model

spm_encode --model=${MODEL} < ./data/sample/train.mwl >./data/sample/train.spm.mwl
spm_encode --model=${MODEL} < ./data/sample/train.msl >./data/sample/train.spm.msl
spm_encode --model=${MODEL} < ./data/sample/test.mwl >./data/sample/test.spm.mwl
spm_encode --model=${MODEL} < ./data/sample/test.msl >./data/sample/test.spm.msl
