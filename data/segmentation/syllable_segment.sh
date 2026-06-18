#!/bin/bash

# Usage:
# bash segmentation/syllable_segment.sh input.txt output.txt

INPUT=$1
OUTPUT=$2

perl sylbreak.pl -i $INPUT > $OUTPUT
