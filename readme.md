<div align="center">

# Local AI Chatbot (Hugging Face)

An offline chatbot running entirely on your machine using Hugging Face's `DistilGPT-2` model.

![Python](https://img.shields.io/badge/Python-3.7%2B-blue)
![License: MIT](https://img.shields.io/badge/License-MIT-green)
![Offline](https://img.shields.io/badge/Status-Offline-brightgreen)

</div>

---

| **Category** | **Details** |
|---------------|-------------|
| Model | Hugging Face DistilGPT-2 |
| Language | Python 3.7+ |
| Auth | No API key needed! |
| Interface | Command-line (Terminal) |
| Network | Offline after first download |

---

## Table of Contents
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Performance Notes](#performance-notes)
- [Advantages and Limitations](#advantages-and-limitations)
- [Upgrading](#upgrading)
- [Troubleshooting](#troubleshooting)
- [License](#license)

---

## Features
- Runs completely offline (no API keys needed!)
- Powered by DistilGPT-2 from Hugging Face
- No usage costs or rate limits
- Privacy-focused - all processing happens locally
- One-time model download (~350MB)

---

## Prerequisites
- **Python 3.7+**
- **2GB+ RAM** (for model loading)
- **Internet connection** for initial model download (one-time only)

---

## Installation

Clone this repository:
```bash
git clone https://github.com/sirrakanthikran/huggingface-local-chatbot.git
cd huggingface-local-chatbot
```
## Install required dependencies:

Note: First run will download the model (~350MB). Subsequent runs use the cached model.
### Usage
Run the chatbot:

```
python chatbot.py
```
### Example conversation:
```
Loading model... (this may take a minute on first run)
Model loaded! Chatbot ready.

You: What is machine learning?
Bot: Machine learning is a type of artificial intelligence that...

You: quit
Goodbye!
```

## How It Works
This chatbot uses:
- Model: DistilGPT-2 (distilled version of GPT-2)
- Size: Lightweight and fast (~350MB)
- Processing: All computation happens on your CPU/GPU
- Privacy: Your conversations never leave your computer
- Technology: Hugging Face Transformers library

## Project Structure
```
huggingface-local-chatbot/
├── chatbot.py          # Main chatbot script
└── README.md           # This file
```
## Performance Notes
- First run downloads model from Hugging Face (one-time ~350MB)
- Response generation may take 2-10 seconds depending on your hardware
- GPU acceleration available if PyTorch is configured with CUDA
- Model is cached locally in ~/.cache/huggingface/

---
## Advantages and Limitations
### Advantages of Local Models
- No API costs - Completely free to use
- Works offline - No internet needed after download
- Complete privacy - Data stays on your machine
- No rate limits - Use as much as you want
- Full control - Customize and modify freely

### Limitations

- Smaller model - Less sophisticated responses than GPT-3.5/Gemini
- Hardware dependent - Requires computational resources
- Slower responses - Takes 2-10 seconds per response
- Limited context - Shorter conversation memory

## Upgrading
### Want better responses? Try larger models:
```
model_name = "gpt2-medium" # or "gpt2-large"
```
### Note: Larger models require more RAM and processing time:

- gpt2 (distilgpt2): ~350MB, fastest
- gpt2-medium: ~1.5GB, better quality
- gpt2-large: ~3GB, best quality (requires 8GB+ RAM)

## Troubleshooting

Command not found: python → Try python3 instead of python.

ModuleNotFoundError: No module named 'transformers' → Run pip install transformers torch.

Model download fails → Check internet connection. Model downloads to ~/.cache/huggingface/.

Out of memory error → Your system doesn't have enough RAM. Try closing other applications or use a smaller model.

Slow responses → Normal for CPU processing. GPU acceleration speeds this up significantly.

Windows-specific issues → Ensure you have Microsoft Visual C++ 14.0 or greater installed.

## License
MIT License — feel free to use and modify.

---
## Author
Dr. Kanthi Kiran Sirra   
GitHub: @sirrakanthikran
---
Made with ❤️ using Hugging Face Transformers