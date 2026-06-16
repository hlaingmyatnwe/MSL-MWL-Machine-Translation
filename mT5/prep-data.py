import os
import pandas as pd

def prepare_translation_datasets(data_path):
    with open(os.path.join(data_path, "train.msl"), "r", encoding="utf-8") as f:
        myanmar_sl = f.readlines()
        myanmar_sl = [text.strip("\n") for text in myanmar_sl]
 
    with open(os.path.join(data_path, "train.mwl"), "r", encoding="utf-8") as f:
        myanmar_text = f.readlines()
        myanmar_text = [text.strip("\n") for text in myanmar_text]

    data = []
    for msl, mwl in zip(myanmar_sl, myanmar_text):
        data.append(["translate myanmar sign language to myanmar text", msl, mwl])
        data.append(["translate myanmar text to myanmar sign language", mwl, msl])

    train_df = pd.DataFrame(data, columns=["prefix", "input_text", "target_text"])

    with open(os.path.join(data_path, "test.msl"), "r", encoding="utf-8") as f:
        myanmar_sl = f.readlines()
        myanmar_sl = [text.strip("\n") for text in myanmar_sl]

    with open(os.path.join(data_path, "test.mwl"), "r", encoding="utf-8") as f:
        myanmar_text = f.readlines()
        myanmar_text = [text.strip("\n") for text in myanmar_text]

    data = []
    for msl, mwl in zip(myanmar_sl, myanmar_text):
        data.append(["Translate myanmar sign language to myanmar text", msl, mwl])
        data.append(["Translate myanmar text to myanmar sign language", mwl, msl])

    eval_df = pd.DataFrame(data, columns=["prefix", "input_text", "target_text"])

    return train_df, eval_df

if __name__ == "__main__":
    os.makedirs("data/mwl-msl", exist_ok=True)
    
    train_df, eval_df = prepare_translation_datasets("data/mwl-msl")
    train_df.to_csv("data/train.tsv", sep="\t", index=False)
    eval_df.to_csv("data/eval.tsv", sep="\t", index=False)
    print("Data preparation completed successfully.")
