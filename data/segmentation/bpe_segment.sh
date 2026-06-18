#!/bin/bash

# Usage:
# bash segmentation/bpe_segment.sh myPos.txt train.txt train.bpe.txt

MYPOS=$1
INPUT=$2
OUTPUT=$3

subword-nmt learn-bpe < $MYPOS > bpe_mypos.codes
subword-nmt apply-bpe -c bpe_mypos.codes < $INPUT > $OUTPUT
