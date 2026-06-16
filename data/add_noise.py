# Generating Deletion Noise Parallel Assets...
# python add_noise.py data/mypos.txt --delete_probability 0.1 > data/delete.noisy

# Generating Word-Order Perturbation Parallel Assets...
# python add_noise.py data/mypos.txt --permutation_range 3 > data/wordOrder.noisy

import argparse
import random

def delete_tokens(tokens, prob=0.1):
    """Randomly deletes words/tokens from a sentence with a given probability."""
    return [token for token in tokens if random.random() > prob]

def permute_tokens(tokens, range_limit=3):
    """Randomly swaps adjacent tokens within a specific local range boundary."""
    n = len(tokens)
    if n < 2:
        return tokens
    
    # Create a copy to perform local mutations
    shuffled = list(tokens)
    for i in range(n):
        # Pick a random target index within the range limit
        j = random.randint(max(0, i - range_limit), min(n - 1, i + range_limit))
        # Local token swapping operation
        shuffled[i], shuffled[j] = shuffled[j], shuffled[i]
    return shuffled

def main():
    parser = argparse.ArgumentParser(description="Automated Perturbation Engine for GEC Data Construction")
    parser.add_argument("input_file", help="Path to the clean monolingual corpus text file")
    parser.add_argument("--delete_probability", type=float, default=0.1, help="Word deletion probability threshold")
    parser.add_argument("--permutation_range", type=int, default=3, help="Local word-order permutation window size")
    args = parser.parse_args()

    with open(args.input_file, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines()]

    for line in lines:
        if not line:
            continue
            
        # Segment line by spaces (applicable across word/syllable/subword tokens)
        tokens = line.split()
        
        # Apply structured perturbations sequentially depending on execution state
        if args.delete_probability > 0:
            modified_tokens = delete_tokens(tokens, prob=args.delete_probability)
        else:
            modified_tokens = permute_tokens(tokens, range_limit=args.permutation_range)
            
        print(" ".join(modified_tokens))

if __name__ == "__main__":
    # Seed fixed to enforce absolute replication consistency
    random.seed(222)
    main()



