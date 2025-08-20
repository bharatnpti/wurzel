# SPDX-FileCopyrightText: 2025 Deutsche Telekom AG
#
# SPDX-License-Identifier: Apache-2.0

import os
from pathlib import Path

# Make sure the custom steps are in the python path
import sys

sys.path.append(str(Path(__file__).parent))

from wurzel.utils import WZ
from wurzel.step_executor import BaseStepExecutor

# Import steps
from wurzel.steps.manual_markdown import ManualMarkdownStep, ManualMarkdownSettings
from wurzel.steps.splitter import SimpleSplitterStep, SplitterSettings
from custom_steps.mongo_push_step import MongoPushStep, MongoPushSettings
from custom_steps.mongo_fetch_step import MongoFetchStep, MongoFetchSettings
from custom_steps.external_embedding_step import (
    ExternalEmbeddingStep,
    ExternalEmbeddingSettings,
)
from wurzel.steps.qdrant.step import QdrantConnectorStep
from wurzel.steps.qdrant.settings import QdrantSettings


if __name__ == "__main__":
    # 1. Read a md file.
    source = WZ(
        ManualMarkdownStep,
        ManualMarkdownSettings(FOLDER_PATH=Path("./data")),
    )

    # 2. transform the md file
    splitter = WZ(SimpleSplitterStep, SplitterSettings(max_chunk_size=1024))

    # 3. push the transformed file to mongo
    mongo_push = WZ(
        MongoPushStep,
        MongoPushSettings(
            mongo_uri=os.getenv("MONGO_URI", "mongodb://localhost:27017/"),
            mongo_db=os.getenv("MONGO_DB", "rag_db"),
            mongo_collection=os.getenv("MONGO_COLLECTION", "documents"),
        ),
    )

    # 4. fetch the documents from mongo
    mongo_fetch = WZ(
        MongoFetchStep,
        MongoFetchSettings(
            mongo_uri=os.getenv("MONGO_URI", "mongodb://localhost:27017/"),
            mongo_db=os.getenv("MONGO_DB", "rag_db"),
            mongo_collection=os.getenv("MONGO_COLLECTION", "documents"),
        ),
    )

    # 5. call external service to create embedding
    embedding = WZ(
        ExternalEmbeddingStep,
        ExternalEmbeddingSettings(
            embedding_service_url=os.getenv(
                "EMBEDDING_SERVICE_URL", "http://localhost:8080/embed"
            ),
            api_key=os.getenv("EMBEDDING_API_KEY"),
        ),
    )

    # 6. save the embedding and original text to vector db
    qdrant = WZ(
        QdrantConnectorStep,
        QdrantSettings(
            URI=os.getenv("QDRANT_URI", "http://localhost:6333"),
            COLLECTION=os.getenv("QDRANT_COLLECTION", "rag_collection"),
            APIKEY=os.getenv("QDRANT_APIKEY", ""),
        ),
    )

    # Assemble the pipeline
    # The framework currently does not support branching or conditional execution in the pipeline definition.
    # The pipeline is defined as a linear sequence of steps.
    # If a step fails, the pipeline execution will stop.
    # To meet the requirement "if step 3 passed then...", we will have two pipelines.
    # The first pipeline will read, transform, and push to MongoDB.
    # The second pipeline will fetch from MongoDB, create embeddings, and save to the vector DB.
    # We will run them sequentially.

    pipeline_part1 = source >> splitter >> mongo_push
    pipeline_part2 = mongo_fetch >> embedding >> qdrant

    print("--- Running Pipeline Part 1: Ingest and Push to MongoDB ---")
    with BaseStepExecutor() as executor:
        executor(pipeline_part1)

    print("\n--- Pipeline Part 1 Finished ---")

    # Before running part 2, we could add a check here to see if the push was successful.
    # For example, by checking the output of the first pipeline run, or by querying MongoDB.
    # For simplicity, we assume it was successful if no exception was raised.

    print("\n--- Running Pipeline Part 2: Fetch, Embed, and Save to Vector DB ---")
    with BaseStepExecutor() as executor:
        executor(pipeline_part2)

    print("\n--- Pipeline Finished ---")
