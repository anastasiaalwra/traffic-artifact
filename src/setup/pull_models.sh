#!/usr/bin/env bash

# List of models to pull
models=(
  "tinyllama"
  "falcon3:1b"
  "granite3.1-moe:1b"
  "deepseek-r1:1.5b"
  "gemma2:2b"
  "qwen:1.8b"
)

# Loop through models and pull each one
for model in "${models[@]}"; do
  echo "Pulling $model..."
  ollama pull "$model"

  if [ $? -eq 0 ]; then
    echo "Successfully pulled $model"
  else
    echo "Failed to pull $model"
  fi

  echo "-----------------------------"
done

echo "All done!"