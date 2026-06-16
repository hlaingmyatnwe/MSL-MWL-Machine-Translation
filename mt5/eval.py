import logging
import sacrebleu
import pandas as pd
from simpletransformers.t5 import T5Model, T5Args

logging.basicConfig(level=logging.INFO)
transformers_logger = logging.getLogger("transformers")
transformers_logger.setLevel(logging.WARNING)

model_args = T5Args()
model_args.max_length = 512
model_args.length_penalty = 1
model_args.num_beams = 10

# Load final fine-tuned model
model = T5Model("mt5", "outputs", args=model_args)

eval_df = pd.read_csv("data/eval.tsv", sep="\t").astype(str)

msl_truth = [eval_df.loc[eval_df["prefix"] == "Translate myanmar text to myanmar sign language"]["target_text"].tolist()]
to_msl = eval_df.loc[eval_df["prefix"] == "Translate myanmar text to myanmar sign language"]["input_text"].tolist()

mwl_truth = [eval_df.loc[eval_df["prefix"] == "Translate myanmar sign language to myanmar text"]["target_text"].tolist()]
to_mwl = eval_df.loc[eval_df["prefix"] == "Translate myanmar sign language to myanmar text"]["input_text"].tolist()

# Predict Direction 1: MWL -> MSL
msl_preds = model.predict(to_msl)
mwl_msl_bleu = sacrebleu.corpus_bleu(msl_preds, msl_truth)
print("--------------------------")
print("Myanmar Text to Myanmar Sign Language BLEU: ", my_msl_bleu.score)

# Predict Direction 2: MSL -> MWL
mwl_preds = model.predict(to_mwl)
msl_mwl_bleu = sacrebleu.corpus_bleu(mwl_preds, mwl_truth)
print("Myanmar Sign Language to Myanmar Text BLEU: ", msl_mwl_bleu.score)
