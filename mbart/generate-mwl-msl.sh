#!/bin/bash

export LC_ALL=en_US.UTF-8
export LANG=en_US.UTF-8

langs=ar_AR,cs_CZ,de_DE,en_XX,es_XX,et_EE,fi_FI,fr_XX,gu_IN,hi_IN,it_IT,ja_XX,kk_KZ,ko_KR,lt_LT,lv_LV,my_MM,ne_NP,nl_XX,ro_RO,ru_RU,si_LK,tr_TR,vi_VN,zh_CN,af_ZA,az_AZ,bn_IN,fa_IR,he_IL,hr_HR,id_ID,ka_GE,km_KH,mk_MK,ml_IN,mn_MN,mr_IN,pl_PL,ps_AF,pt_XX,sv_SE,sw_KE,ta_IN,te_IN,th_TH,tl_XX,uk_UA,ur_PK,xh_ZA,gl_ES,sl_SI

model=~/mbart_exp/checkpoints/msl-mwl-output
DATA_PATH=~/mbart_exp/data_preprocessed/msl-mwl
SPM_PATH=~/mbart_exp/mbart50.pretrained

# Execute Inference decoding Pipeline
fairseq-generate $DATA_PATH \
  --path $model/checkpoint_best.pt \
  --task translation_from_pretrained_bart \
  --gen-subset test \
  -t msl -s mwl \
  --bpe 'sentencepiece' --sentencepiece-model $SPM_PATH/sentence.bpe.model \
  --iter-decode-max-iter 10 --iter-decode-eos-penalty 0 \
  --beam 5 --remove-bpe 'sentencepiece' \
  --batch-size 32 --langs $langs > evaluation_outputs.txt
