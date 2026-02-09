import numpy as np
import pandas as pd
from pymongo import MongoClient
from sentence_transformers import SentenceTransformer
from langchain_google_genai import ChatGoogleGenerativeAI
from deep_translator import GoogleTranslator
from gtts import gTTS
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Setup
client = MongoClient("mongodb://localhost:27017/")
db = client["veda_db"]
collection = db["papers"]
model = SentenceTransformer('all-MiniLM-L6-v2')

from langchain_groq import ChatGroq

llm = ChatGroq(
    model_name="llama-3.3-70b-versatile",
    temperature=0.7,
    api_key=os.getenv("GROQ_API_KEY")
)


def get_best_match_paper(query_text, exclude_title=None):
    """
    The Core Engine: Uses Vector Math to find the most relevant paper
    without needing an external Vector DB.
    """
    # 1. Load Data into RAM (Pandas)
    # Fetching only necessary fields for speed
    cursor = collection.find({}, {"title": 1, "abstract": 1, "embedding": 1, "domain": 1, "_id": 0})
    df = pd.DataFrame(list(cursor))

    if df.empty:
        return None

    # 2. Vectorize the User's Query
    query_vector = model.encode(query_text)

    # 3. The Math (Cosine Similarity)
    # Convert list column to a proper Matrix
    corpus_matrix = np.array(df['embedding'].tolist())

    # Dot Product (similarity score)
    scores = np.dot(corpus_matrix, query_vector)

    # 4. Rank Results
    df['score'] = scores
    df = df.sort_values(by='score', ascending=False)

    # Filter: Don't pick the same paper we just used
    if exclude_title:
        df = df[df['title'] != exclude_title]

    return df.iloc[0]  # Return the winner


def generate_hypothesis(source_domain, target_domain):
    """
    Orchestrates the discovery process.
    """
    # Step 1: Pick a random 'Seed' paper from Domain A
    # (In a real app, user might search, but random is better for 'Discovery')
    pipeline = [{"$match": {"domain": source_domain}}, {"$sample": {"size": 1}}]
    source_doc = list(collection.aggregate(pipeline))[0]

    # Step 2: Use NumPy to find a relevant paper in Domain B
    # We ask: "What in biology relates to this physics concept?"
    query = f"Applications of {source_doc['title']} in {target_domain}"
    target_doc = get_best_match_paper(query, exclude_title=source_doc['title'])

    # Step 3: LLM Synthesis
    prompt = f"""
    Act as a Nobel Scientist. Connect these two seemingly unrelated papers:

    PAPER A (Mechanism): {source_doc['title']}
    Summary: {source_doc['abstract']}

    PAPER B (Problem): {target_doc['title']}
    Summary: {target_doc['abstract']}

    TASK: Write a research hypothesis titled "Project Veda".
    Explain how the Mechanism in A solves the Problem in B.
    Keep it concise (4 sentences max) but technical.
    """

    response = llm.invoke(prompt)
    return response.content, source_doc, target_doc


def sovereign_translate(text):
    """
    Translates to Hindi for local accessibility.
    """
    # Use deep-translator instead of googletrans
    hindi_text = GoogleTranslator(source='auto', target='hi').translate(text)

    tts = gTTS(text=hindi_text, lang='hi')
    tts.save("veda_audio.mp3")

    return hindi_text, "veda_audio.mp3"