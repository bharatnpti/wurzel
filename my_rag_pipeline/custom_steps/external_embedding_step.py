# SPDX-FileCopyrightText: 2025 Deutsche Telekom AG
#
# SPDX-License-Identifier: Apache-2.0

import os
import requests
import pandas as pd
from pandera.typing import DataFrame
from wurzel.datacontract.common import MarkdownDataContract
from wurzel.step.settings import Settings
from wurzel.step.typed_step import TypedStep
from wurzel.steps.embedding.data import EmbeddingResult


class ExternalEmbeddingSettings(Settings):
    """Settings for the external embedding step."""

    embedding_service_url: str
    api_key: str | None = None


class ExternalEmbeddingStep(
    TypedStep[
        ExternalEmbeddingSettings,
        list[MarkdownDataContract],
        DataFrame[EmbeddingResult],
    ]
):
    """
    A step that calls an external service to create embeddings.
    """

    def run(self, inpt: list[MarkdownDataContract]) -> DataFrame[EmbeddingResult]:
        """
        Calls the external embedding service for each document.
        """
        if not inpt:
            return DataFrame[EmbeddingResult]([])

        embeddings = []
        for doc in inpt:
            headers = {}
            if self.settings.api_key:
                headers["Authorization"] = f"Bearer {self.settings.api_key}"

            try:
                response = requests.post(
                    self.settings.embedding_service_url,
                    json={"text": doc.md},
                    headers=headers,
                    timeout=60,
                )
                response.raise_for_status()
                vector = response.json()["embedding"]

                embeddings.append(
                    {
                        "text": doc.md,
                        "url": doc.url,
                        "vector": vector,
                        "keywords": doc.keywords,
                    }
                )
            except requests.exceptions.RequestException as e:
                print(f"Error calling embedding service: {e}")
                # Optionally, you could raise an exception or handle the error in another way
                continue

        if not embeddings:
            return DataFrame[EmbeddingResult]([])

        df = pd.DataFrame(embeddings)
        return DataFrame[EmbeddingResult](df)
