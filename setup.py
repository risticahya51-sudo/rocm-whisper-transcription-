from setuptools import setup, find_packages

setup(
    name="rocm-whisper-transcription",
    version="0.1.0",
    description="Real-time speech-to-text pipeline on AMD GPUs using Whisper and custom ROCm kernels for streaming audio transcription.",
    author="Developer",
    license="MIT",
    packages=find_packages(),
    python_requires=">=3.10",
    install_requires=[
        "torch>=2.1.0",
        "numpy>=1.24.0",
        "pyyaml>=6.0",
    ],
)
