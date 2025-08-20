# SPDX-FileCopyrightText: 2025 Deutsche Telekom AG
#
# SPDX-License-Identifier: Apache-2.0

from pymongo import MongoClient
from wurzel.datacontract.common import MarkdownDataContract
from wurzel.step.settings import Settings
from wurzel.step.typed_step import TypedStep


class MongoFetchSettings(Settings):
    """Settings for the MongoDB fetch step."""

    mongo_uri: str
    mongo_db: str
    mongo_collection: str


class MongoFetchStep(TypedStep[MongoFetchSettings, None, list[MarkdownDataContract]]):
    """
    A step that fetches markdown data from a MongoDB collection.
    """

    def __init__(self, settings: MongoFetchSettings):
        super().__init__(settings)
        self.client = MongoClient(self.settings.mongo_uri)
        self.db = self.client[self.settings.mongo_db]
        self.collection = self.db[self.settings.mongo_collection]

    def run(self, inpt: None) -> list[MarkdownDataContract]:
        """
        Fetches the markdown data from the MongoDB collection.
        """
        documents = self.collection.find()
        markdown_contracts = [MarkdownDataContract(**doc) for doc in documents]
        print(f"Fetched {len(markdown_contracts)} documents from MongoDB.")
        return markdown_contracts

    def finalize(self) -> None:
        """
        Closes the MongoDB connection.
        """
        self.client.close()
        print("MongoDB connection closed.")
