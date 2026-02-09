import arxiv
import os
from pymongo import MongoClient
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()

# 1. Connect to Local MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["veda_db"]
collection = db["papers"]

# 2. Load Local Embedding Model (Sovereign Tech)
# This runs 100% offline on your CPU
print("Loading AI Model (this may take a minute)...")
model = SentenceTransformer('all-MiniLM-L6-v2')


def ingest_papers(topic, domain_tag):
    print(f"📥 Fetching papers for: {topic}...")
    search = arxiv.Search(
        query=topic,
        max_results=20,  # Fetch 20 papers
        sort_by=arxiv.SortCriterion.Relevance
    )

    papers_data = []
    for result in search.results():
        # Check if already exists to avoid duplicates
        if collection.count_documents({"url": result.entry_id}) == 0:
            # Generate Vector (The Magic Part)
            # We combine Title + Abstract for the best search context
            full_text = f"{result.title}. {result.summary}"
            vector = model.encode(full_text).tolist()  # Convert numpy array to list for MongoDB

            doc = {
                "title": result.title,
                "abstract": result.summary,
                "url": result.entry_id,
                "domain": domain_tag,
                "embedding": vector  # Storing the math here
            }
            papers_data.append(doc)

    if papers_data:
        collection.insert_many(papers_data)
        print(f"✅ Stored {len(papers_data)} new papers for {topic}")
    else:
        print("⚠️ No new papers found or all duplicates.")


if __name__ == "__main__":
    # Clear DB for a fresh start (Optional)
    # collection.delete_many({})

    ingest_papers("quantum entanglement", "physics")
    ingest_papers("crispr gene editing", "biology")
    ingest_papers("carbon capture materials", "chemistry")

    print(f"Total Papers in DB: {collection.count_documents({})}")