#!/bin/bash

# System-level dependencies
apt-get update && apt-get install -y tshark zstd curl unzip

# Ollama installation
curl -sSL https://ollama.ai/install.sh | bash

# Python dependencies
pip install -r requirements.txt