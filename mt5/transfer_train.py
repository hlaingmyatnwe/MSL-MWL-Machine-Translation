import logging
import pandas as pd
from simpletransformers.t5 import T5Model, T5Args

logging.basicConfig(level=logging.INFO)
transformers_logger = logging.getLogger("transformers")
transformers_logger.setLevel(logging.WARNING)

train_df = pd.read_csv("data/train.tsv", sep="\t").astype(str)
eval_df = pd.read_csv("data/eval.tsv", sep="\t").astype(str)

train_df["prefix"] = ""
eval_df["prefix"] = ""

model_args = T5Args()
model_args.max_seq_length = 512                
model_args.train_batch_size = 20                
model_args.eval_batch_size = 20
model_args.num_train_epochs = 1500              

model_args.evaluate_during_training = True
model_args.evaluate_during_training_steps = 2000
model_args.use_early_stopping = True
model_args.early_stopping_patience = 30          
model_args.early_stopping_min_delta = 0.001     
model_args.early_stopping_metric = "eval_loss"

# Operational configurations
model_args.use_multiprocessing = False
model_args.fp16 = False
model_args.save_steps = -1
model_args.save_eval_checkpoints = False
model_args.no_cache = True
model_args.reprocess_input_data = True
model_args.overwrite_output_dir = True
model_args.preprocess_inputs = False
model_args.num_return_sequences = 1

# *** Transfer Learning: Load from the ASL-pretrained Parent Checkpoint Path ***
parent_checkpoint_path = "checkpoints/asl_parent_outputs"

model = T5Model("mt5", parent_checkpoint_path, args=model_args)

# Execute Fine-tuning pipeline (Child MT model training)
if __name__ == "__main__":
    model.train_model(train_df, eval_data=eval_df)
