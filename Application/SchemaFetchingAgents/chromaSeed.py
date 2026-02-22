# Run this once to reset Chroma schema to match Option B
# (no FiscalYear nodes — revenue lives on REPORTED_REVENUE relationship)

import chromadb
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True}
)

chroma_client = chromadb.PersistentClient(path="./chroma_store")

# Delete old collection and recreate clean
chroma_client.delete_collection("schema")
schema_collection = chroma_client.get_or_create_collection(
    name="schema",
    metadata={"hnsw:space": "cosine"}
)
print("Cleared old schema collection.")

# New schema — Option B
new_schema = [
    {"type": "node",         "name": "Company"},
    {"type": "node",         "name": "RevenueRecord"},
    {"type": "relationship", "name": "REPORTED_REVENUE"},
    {"type": "property",     "name": "revenue"},
    {"type": "property",     "name": "annual_revenue"},
    {"type": "property",     "name": "total_net_sales"},
    {"type": "property",     "name": "year"},
    {"type": "property",     "name": "end_date"},
    {"type": "property",     "name": "ticker"},
    {"type": "property",     "name": "name"},
]

for element in new_schema:
    embed_text = f"{element['type']} {element['name']}"
    vector = embeddings.embed_query(embed_text)
    vector_id = f"{element['type']}_{element['name'].lower()}"

    schema_collection.upsert(
        ids=[vector_id],
        embeddings=[vector],
        documents=[embed_text],
        metadatas=[{
            "type": element["type"],
            "name": element["name"],
            "auto_generated": "false"
        }]
    )

print(f"Seeded {len(new_schema)} schema elements.")
print("Items in collection:", schema_collection.count())