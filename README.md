# My RAG Pipeline

A Retrieval-Augmented Generation (RAG) pipeline built with the Wurzel framework, featuring MongoDB integration and Qdrant vector database.

## Features

- **Document Processing**: Markdown file ingestion and text splitting
- **MongoDB Integration**: Document storage and retrieval
- **External Embedding Service**: Integration with external embedding APIs
- **Vector Database**: Qdrant integration for similarity search
- **Modular Pipeline**: Custom steps for MongoDB operations and external services

## Project Structure

```
my_rag_pipeline/
├── custom_steps/
│   ├── external_embedding_step.py    # External embedding service integration
│   ├── mongo_fetch_step.py          # MongoDB document retrieval
│   └── mongo_push_step.py           # MongoDB document storage
├── data/
│   └── sample.md                     # Sample markdown document
└── pipeline.py                       # Main pipeline orchestration
```

## Prerequisites

- Python 3.11+
- MongoDB instance
- Qdrant vector database
- External embedding service

## Installation

This project uses `uv` as the package manager for fast dependency resolution and installation.

### 1. Install uv

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
```

### 2. Clone and setup the project

```bash
git clone <repository-url>
cd wurzel
uv sync
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

## Configuration

Copy the environment template and configure your services:

```bash
cp env.example .env
```

Edit `.env` with your configuration:

```bash
# MongoDB Configuration
MONGO_URI=mongodb://localhost:27017/
MONGO_DB=rag_db
MONGO_COLLECTION=documents

# External Embedding Service
EMBEDDING_SERVICE_URL=http://localhost:8080/embed
EMBEDDING_API_KEY=your_api_key_here

# Qdrant Vector Database
QDRANT_URI=http://localhost:6333
QDRANT_COLLECTION=rag_collection
QDRANT_APIKEY=your_qdrant_api_key_here
```

## Usage

### Running the Pipeline

```bash
python my_rag_pipeline/pipeline.py
```

The pipeline executes in two parts:

1. **Part 1**: Document ingestion and MongoDB storage
   - Read markdown files
   - Split text into chunks
   - Store in MongoDB

2. **Part 2**: Embedding generation and vector storage
   - Fetch documents from MongoDB
   - Generate embeddings via external service
   - Store in Qdrant vector database

### Custom Steps

The project includes custom steps for:

- **MongoPushStep**: Stores markdown documents in MongoDB
- **MongoFetchStep**: Retrieves documents from MongoDB
- **ExternalEmbeddingStep**: Calls external embedding service

## Dependencies

### Core Dependencies
- `wurzel`: RAG pipeline framework
- `pymongo`: MongoDB driver
- `requests`: HTTP client
- `pandas`: Data manipulation
- `qdrant-client`: Vector database client
- `pandera`: Data validation

### Development Dependencies
- `pytest`: Testing framework
- `black`: Code formatter
- `flake8`: Linter
- `mypy`: Type checker

## Development

### Code Formatting

```bash
uv run black .
```

### Linting

```bash
uv run flake8 .
```

### Type Checking

```bash
uv run mypy .
```

### Testing

```bash
uv run pytest
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `MONGO_URI` | MongoDB connection string | `mongodb://localhost:27017/` |
| `MONGO_DB` | MongoDB database name | `rag_db` |
| `MONGO_COLLECTION` | MongoDB collection name | `documents` |
| `EMBEDDING_SERVICE_URL` | External embedding service URL | `http://localhost:8080/embed` |
| `EMBEDDING_API_KEY` | API key for embedding service | None |
| `QDRANT_URI` | Qdrant server URL | `http://localhost:6333` |
| `QDRANT_COLLECTION` | Qdrant collection name | `rag_collection` |
| `QDRANT_APIKEY` | Qdrant API key | None |

## License

SPDX-License-Identifier: Apache-2.0

Copyright 2025 Deutsche Telekom AG
