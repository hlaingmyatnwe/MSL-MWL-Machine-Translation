#!/bin/bash
DATA=~/mbart_exp/data/msl-mwl
TRAIN=train
TEST=test
SRC=msl
TGT=mwl
NAME=msl-mwl
DEST=~/mbart_exp/data_preprocessed

DICT=~/mbart_exp/mbart50.pretrained/dict.my_MM.txt

fairseq-preprocess \
  --source-lang ${SRC} \
  --target-lang ${TGT} \
  --trainpref ${DATA}/${TRAIN}.spm \
  --testpref ${DATA}/${TEST}.spm \
  --destdir ${DEST}/${NAME} \
  --thresholdtgt 0 \
  --thresholdsrc 0 \
  --srcdict ${DICT} \
  --tgtdict ${DICT} \
  --workers 70
