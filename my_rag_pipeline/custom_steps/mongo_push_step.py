# SPDX-FileCopyrightText: 2025 Deutsche Telekom AG
#
# SPDX-License-Identifier: Apache-2.0

from pymongo import MongoClient
from wurzel.datacontract.common import MarkdownDataContract
from wurzel.step.settings import Settings
from wurzel.step.typed_step import TypedStep


class MongoPushSettings(Settings):
    """Settings for the MongoDB push step."""

    mongo_uri: str
    mongo_db: str
    mongo_collection: str


class MongoPushStep(
    TypedStep[MongoPushSettings, list[MarkdownDataContract], list[MarkdownDataContract]]
):
    """
    A step that pushes markdown data to a MongoDB collection.
    """

    def __init__(self, settings: MongoPushSettings):
        super().__init__(settings)
        self.client = MongoClient(self.settings.mongo_uri)
        self.db = self.client[self.settings.mongo_db]
        self.collection = self.db[self.settings.mongo_collection]

    def run(self, inpt: list[MarkdownDataContract]) -> list[MarkdownDataContract]:
        """
        Pushes the markdown data to the MongoDB collection.
        """
        if not inpt:
            return []

        documents = [doc.model_dump() for doc in inpt]
        self.collection.insert_many(documents)
        print(f"Inserted {len(documents)} documents into MongoDB.")

        return inpt

    def finalize(self) -> None:
        """
        Closes the MongoDB connection.
        """
        self.client.close()
        print("MongoDB connection closed.")
