# Bengali BPE Tokenizer

A custom Byte Pair Encoding (BPE) tokenizer trained specifically for Bengali text. This project implements a BPE tokenizer from scratch and provides a web interface for tokenizing Bengali text.

## 📌 Problem Statement

This project was developed as part of an assignment to build a custom BPE tokenizer for an Indian language with the following requirements:

- ✅ **Vocabulary Size**: Must have 5000+ tokens
- ✅ **Compression Ratio**: Must achieve a compression ratio of 3 or above

### Requirements Met

| Requirement | Target | Achieved | Status |
|------------|--------|----------|--------|
| Vocabulary Size | ≥ 5,000 tokens | **9,415 merges** (9,671 total tokens) | ✅ **Exceeded** |
| Compression Ratio | ≥ 3.0X | **11.51X** | ✅ **Exceeded** |

The tokenizer successfully meets and exceeds all specified requirements!

## 🌐 Live Demo

Try the tokenizer online: [Bengali BPE Tokenizer on Hugging Face Spaces](https://code4koustav-bengali-tokeniser.hf.space/)

## 📋 Features

- **Custom BPE Implementation**: Built from scratch using Python
- **Bengali Language Support**: Optimized for Bengali text with proper Unicode handling
- **High Compression Ratio**: Achieves ~11.5X compression ratio
- **Interactive Web Interface**: Easy-to-use Gradio interface for tokenization
- **Hugging Face Deployment**: Ready-to-deploy on Hugging Face Spaces

## 🏗️ Project Structure

```
ERA_V4-S11/
├── app.py                      # Gradio interface for Hugging Face deployment
├── BPE_Training_Notebook.ipynb # Jupyter notebook for training the tokenizer
├── bpe_tokenizer.pkl           # Trained BPE tokenizer model (pickle format)
├── bengali_data.txt            # Bengali text corpus used for training
├── requirements.txt            # Python dependencies
└── README.md                   # This file

```

## 🎓 Training Process

The BPE tokenizer is trained using the `BPE_Training_Notebook.ipynb` notebook:

1. **Data Preparation**: Bengali text is extracted from JSONL format
2. **Preprocessing**: Text is split into chunks using regex pattern matching for Bengali characters
3. **BPE Training**: 
   - Starts with byte-level vocabulary (256 tokens)
   - Iteratively merges most frequent pairs
   - Target vocabulary size: 10,000 tokens
   - Achieves compression ratio of ~11.5X
4. **Model Saving**: Trained model is saved as `bpe_tokenizer.pkl`

### Training Statistics

- **Total Characters**: 338,715
- **Unique Characters**: 141
- **Total Tokens (before BPE)**: 897,856
- **Final Tokens (after BPE)**: ~77,979
- **Compression Ratio**: **11.51X** ✅ (Requirement: ≥ 3.0X)
- **Vocabulary Size**: **9,415 merges** + 256 base tokens = **9,671 total tokens** ✅ (Requirement: ≥ 5,000 tokens)
- Training stopped when pair frequency < 2

## 🌐 Hugging Face Deployment

The `app.py` file is configured for deployment on Hugging Face Spaces:

1. Create a new Space on [Hugging Face](https://huggingface.co/spaces)
2. Upload the following files:
   - `app.py`
   - `bpe_tokenizer.pkl`
   - `requirements.txt`
3. The Space will automatically deploy the Gradio interface

### Deployment Files

- **app.py**: Main application file with Gradio interface
- **bpe_tokenizer.pkl**: Pre-trained tokenizer model
- **requirements.txt**: Python dependencies

## 🔧 How It Works

1. **Encoding Process**:
   - Text is pre-tokenized using regex to separate Bengali text, punctuation, and whitespace
   - Each chunk is converted to bytes
   - BPE merges are applied iteratively in the learned order
   - Returns list of token IDs

2. **Decoding Process**:
   - Token IDs are mapped back to byte sequences using vocabulary
   - Byte sequences are decoded to UTF-8 text

## 📝 Example

**Input Text:**
```
আজকে আমরা বাংলার উৎসব প্রবন্ধ রচনাটি নিয়ে বিস্তারিত তোমাদের নোট দিতে চলেছি।
```

**Token IDs:**
```
[4596, 366, 737, 3094, 275, 7604, 7780, 7701, 270, 1051, 2185, 3172, 6445, 7741, 1044, 8981, 1335]
```

**Decoded Text:**
```
আজকে আমরা বাংলার উৎসব প্রবন্ধ রচনাটি নিয়ে বিস্তারিত তোমাদের নোট দিতে চলেছি।
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available for educational purposes.

## 🔗 Links

- **Live Demo**: [Bengali BPE Tokenizer](https://code4koustav-bengali-tokeniser.hf.space/)
- **Hugging Face Spaces**: [Hugging Face](https://huggingface.co/spaces)

## 👤 Author

Created for Bengali NLP tokenization tasks.

---

**Note**: This tokenizer is specifically optimized for Bengali text and may not perform optimally on other languages without retraining.

