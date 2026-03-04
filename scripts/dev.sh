#!/bin/bash

# Development script for My RAG Pipeline
# Usage: ./scripts/dev.sh [command]

set -e

# Ensure we're in the project root
cd "$(dirname "$0")/.."

# Activate virtual environment
source .venv/bin/activate

case "$1" in
    "format")
        echo "Formatting code with black..."
        uv run black .
        ;;
    "lint")
        echo "Running flake8 linter..."
        uv run flake8 .
        ;;
    "typecheck")
        echo "Running mypy type checker..."
        uv run mypy .
        ;;
    "test")
        echo "Running tests..."
        uv run pytest
        ;;
    "install")
        echo "Installing dependencies..."
        uv sync
        ;;
    "run")
        echo "Running the RAG pipeline..."
        python my_rag_pipeline/pipeline.py
        ;;
    "clean")
        echo "Cleaning up..."
        rm -rf .venv
        rm -rf __pycache__
        find . -name "*.pyc" -delete
        find . -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true
        ;;
    *)
        echo "Usage: $0 [command]"
        echo ""
        echo "Commands:"
        echo "  format     - Format code with black"
        echo "  lint       - Run flake8 linter"
        echo "  typecheck  - Run mypy type checker"
        echo "  test       - Run tests"
        echo "  install    - Install dependencies"
        echo "  run        - Run the RAG pipeline"
        echo "  clean      - Clean up virtual environment and cache"
        ;;
esac

