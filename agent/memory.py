import chromadb
from chromadb.config import Settings

class Memory:

    def __init__(self):
        self.client = chromadb.Client(Settings())
        self.collection = self.client.get_or_create_collection("autoclaw")

    def store(self, text):
        self.collection.add(
            documents=[text],
            ids=[str(hash(text))]
        )

    def retrieve(self, query):
        results = self.collection.query(
            query_texts=[query],
            n_results=3
        )
        return results["documents"]
