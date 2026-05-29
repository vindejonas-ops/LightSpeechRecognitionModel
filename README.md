# LightSpeechRecognitionModel

![Docker](https://img.shields.io/badge/Docker-Ready-2496ed)
![Python](https://img.shields.io/badge/Python-3.10-blue)
![PyTorch](https://img.shields.io/badge/PyTorch-2.3.0-red)
![CUDA](https://img.shields.io/badge/CUDA-12.1-green)

A lightweight speech recognition and speaker diarization model based on Moonshine, PyAnnote, and Transformers.

## Features

- **Moonshine**: Fast and accurate speech recognition
- **PyAnnote**: Speaker diarization (who spoke when)
- **Transformers**: State-of-the-art NLP models integration
- **GPU Support**: CUDA-accelerated inference
- **Jupyter Lab**: Interactive development environment

## Prerequisites

- Docker
- NVIDIA GPU with CUDA support
- docker-compose

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd LightSpeechRecognitionModel
```

### 2. Build and start the container

```bash
cd docker
docker-compose up --build
```

### 3. Access Jupyter Lab

Open your browser and navigate to:
```
http://localhost:8888
```

## Project Structure

```
LightSpeechRecognitionModel/
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
├── src/
│   └── moonshine_diarization/
│       └── __init__.py
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── push-to-hf.yml
├── requirements.txt
├── .gitignore
└── README.md
```

## Development

### Running tests

```bash
docker-compose exec jupyter python -c "import moonshine; import pyannote; import transformers; print('All imports successful!')"
```

### Using local package

```python
from moonshine_diarization import *
```

## License

MIT License