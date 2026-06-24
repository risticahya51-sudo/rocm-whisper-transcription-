# Rocm Whisper Transcription

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![ROCm 6.x](https://img.shields.io/badge/ROCm-6.x-orange.svg)](https://rocm.docs.amd.com/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.x-ee4c2c.svg)](https://pytorch.org/)

Real-time speech-to-text pipeline on AMD GPUs using Whisper and custom ROCm kernels for streaming audio transcription.

---

## Features

- **Whisper large-v3 on ROCm**
- **Real-time streaming transcription**
- **Custom ROCm kernels for mel spectrogram**
- **Voice Activity Detection (VAD)**
- **Multi-language support (100+ languages)**
- **Speaker diarization integration**
- **FastAPI + WebSocket real-time API**
- **Batch processing for large audio files**

---

## Requirements

- **GPU**: AMD Instinct MI250X, MI300X, or compatible CDNA GPU
- **OS**: Ubuntu 22.04 / 24.04
- **ROCm**: 6.1+
- **Python**: 3.10+

---

## Installation

```bash
git clone https://github.com/user/rocm-whisper-transcription.git
cd rocm-whisper-transcription
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

---

## Quick Start

```bash
# Run training
python -m src.train --config configs/default.yaml

# Run inference
python -m src.inference --model checkpoints/best.pt --input data/sample
```

---

## Project Structure

```
rocm-whisper-transcription/
├── README.md
├── LICENSE
├── requirements.txt
├── setup.py
├── configs/
│   └── default.yaml
├── src/
│   ├── __init__.py
│   ├── train.py
│   └── inference.py
├── tests/
│   └── test_basic.py
└── docs/
    └── architecture.md
```

---

## License

MIT License. See [LICENSE](LICENSE) for details.

---

*Built for the AMD GPU ecosystem. Not affiliated with or endorsed by AMD.*
