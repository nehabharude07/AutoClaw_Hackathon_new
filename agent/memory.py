# import chromadb
# from chromadb.config import Settings

# class Memory:

#     def __init__(self):
#         self.client = chromadb.Client(Settings())
#         self.collection = self.client.get_or_create_collection("autoclaw")

#     def store(self, text):
#         self.collection.add(
#             documents=[text],
#             ids=[str(hash(text))]
#         )

#     def retrieve(self, query):
#         results = self.collection.query(
#             query_texts=[query],
#             n_results=3
#         )
#         return results["documents"]



import chromadb
from chromadb.utils import embedding_functions
import uuid


class Memory:

    def __init__(self):
        self.client = chromadb.Client()

        self.embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="all-MiniLM-L6-v2"
        )

        self.collection = self.client.get_or_create_collection(
            name="agent_memory",
            embedding_function=self.embedding_function
        )

    # Store conversation
    def store(self, user_input, response):
        doc_id = str(uuid.uuid4())
        document = f"User: {user_input}\nAgent: {response}"

        self.collection.add(
            documents=[document],
            ids=[doc_id]
        )

    # Retrieve relevant past memory
    def retrieve(self, query, n_results=3):
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )

        if results["documents"]:
            return "\n".join(results["documents"][0])
        return ""