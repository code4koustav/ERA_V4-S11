import gradio as gr
import pickle
import regex as re
from typing import List

# -----------------------------
# 1️⃣ Load saved BPE tokenizer
# -----------------------------
with open("bpe_tokenizer.pkl", "rb") as f:
    bpe_model = pickle.load(f)

vocab = bpe_model["vocab"]
merges = bpe_model["merges"]
merge_order = list(merges.keys())

# -----------------------------
# 2️⃣ Helper functions
# -----------------------------
def get_pairs(word: List[int]):
    pairs = set()
    prev = word[0]
    for b in word[1:]:
        pairs.add((prev, b))
        prev = b
    return pairs

def merge_word(word: List[int], pair, new_token_id):
    new_word = []
    i = 0
    while i < len(word):
        if i < len(word) - 1 and word[i] == pair[0] and word[i+1] == pair[1]:
            new_word.append(new_token_id)
            i += 2
        else:
            new_word.append(word[i])
            i += 1
    return new_word

# -----------------------------
# 3️⃣ Tokenizer class
# -----------------------------
class BengaliBPETokenizer:
    def __init__(self, vocab, merges, merge_order):
        self.vocab = vocab
        self.merges = merges
        self.merge_order = merge_order
        self.regex_pat = re.compile(r""" ?\p{Bengali}+| ?[^\s\p{Bengali}]+|\s+(?!\S)|\s+""")

    def encode(self, text: str) -> List[int]:
        chunks = re.findall(self.regex_pat, text)
        final_tokens = []
        for chunk in chunks:
            word = list(chunk.encode("utf-8"))
            while True:
                pairs = get_pairs(word)
                merge_to_apply = None
                for p in self.merge_order:
                    if p in pairs:
                        merge_to_apply = p
                        break
                if merge_to_apply is None:
                    break
                word = merge_word(word, merge_to_apply, self.merges[merge_to_apply])
            final_tokens.extend(word)
        return final_tokens

    def decode(self, token_ids: List[int]) -> str:
        return b"".join([self.vocab[i] for i in token_ids]).decode("utf-8", errors="ignore")

# -----------------------------
# 4️⃣ Initialize tokenizer
# -----------------------------
tokenizer = BengaliBPETokenizer(vocab, merges, merge_order)

# -----------------------------
# 5️⃣ Gradio interface
# -----------------------------
def tokenize_text(text):
    tokens = tokenizer.encode(text)
    decoded = tokenizer.decode(tokens)
    return text, str(tokens), decoded

iface = gr.Interface(
    fn=tokenize_text,
    inputs=gr.Textbox(lines=4, placeholder="Type Bengali text here..."),
    outputs=[
        gr.Textbox(label="Original Text"),
        gr.Textbox(label="Token IDs"),
        gr.Textbox(label="Decoded Text")
    ],
    title="Bengali BPE Tokenizer",
    description="Enter Bengali text and see how your custom BPE tokenizer tokenizes it."
)

iface.launch()
