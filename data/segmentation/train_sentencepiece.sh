#!/bin/bash

# Usage:
# bash segmentation/train_sentencepiece.sh myPos.txt train.txt output.txt

MYPOS=$1
INPUT=$2
OUTPUT=$3

spm_train \
 --input=$MYPOS \
 --model_prefix=mypos-senPiece \
 --vocab_size=8000 \
 --character_coverage=1.0 \
 --model_type=bpe

spm_encode \
 --model=mypos-senPiece.model \
 --output_format=piece \
 < $INPUT > $OUTPUT
