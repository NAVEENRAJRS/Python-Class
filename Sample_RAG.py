"""
RAG Fundamentals - one runnable demo per topic.
Install:  pip install sentence-transformers chromadb numpy
Run all:  python rag_demo.py      (or run each "# %%" block as a notebook cell)
Optional: set OPENAI_API_KEY to see managed embeddings + a real LLM answer.
"""
import os
import numpy as np

# %% ------------------------------------------------------------------
# 1. EMBEDDINGS - text -> vector of numbers that captures meaning
# ---------------------------------------------------------------------
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")  # local model, 384 dimensions

vec = model.encode("How do I get a refund?")
print("1) Embedding shape:", vec.shape)          # (384,)
print("   First 5 numbers:", vec[:5].round(3)). ## 0.11 0.13 0.14 

# %% ------------------------------------------------------------------
# 2. CHUNKING - split documents into retrievable pieces
# ---------------------------------------------------------------------
def fixed_chunks(text, size=40, overlap=10):
    """Fixed-size chunks (in words) with overlap so ideas aren't cut in half."""
    words, step = text.split(), size - overlap
    return [" ".join(words[i:i + size]) for i in range(0, len(words), step)]

def paragraph_chunks(text):
    """Structure-aware chunking: split on blank lines (paragraphs)."""
    return [p.strip() for p in text.split("\n\n") if p.strip()]

DOC = """Refund policy: Customers can request a refund within 30 days of purchase. Refunds are sent to the original payment method within 5 to 7 business days.

Shipping policy: Orders ship within 2 business days. Standard delivery takes 3 to 5 days, and express delivery takes 1 to 2 days.

Support hours: Our support team is available Monday to Friday, 9 AM to 6 PM IST. You can reach us by email or live chat.

Warranty: All electronics include a one year warranty covering manufacturing defects but not accidental damage."""

chunks = paragraph_chunks(DOC)
print("\n2) Paragraph chunks:", len(chunks))
print("   Fixed chunks (size=20, overlap=5):", len(fixed_chunks(DOC, 20, 5)))

# %% ------------------------------------------------------------------
# 3. SIMILARITY METRICS - how close are two vectors?
# ---------------------------------------------------------------------
def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

def dot(a, b):
    return float(np.dot(a, b))

def euclidean(a, b):
    return float(np.linalg.norm(a - b))

a, b, c = model.encode(["I want my money back",
                        "How do I get a refund?",
                        "What is the weather like?"])
print("\n3) Similarity (higher cosine = more similar)")
print(f"   money back vs refund : cos={cosine(a, b):.2f}  dot={dot(a, b):.2f}  L2={euclidean(a, b):.2f}")
print(f"   money back vs weather: cos={cosine(a, c):.2f}  dot={dot(a, c):.2f}  L2={euclidean(a, c):.2f}")

# %% ------------------------------------------------------------------
# 4. VECTOR DATABASE - store vectors + metadata, search by meaning
# ---------------------------------------------------------------------
import chromadb

client = chromadb.Client()  # in-memory; use PersistentClient(path="db") to save
collection = client.create_collection("policies", metadata={"hnsw:space": "cosine"})

collection.add(
    ids=[f"chunk-{i}" for i in range(len(chunks))],
    documents=chunks,
    embeddings=model.encode(chunks).tolist(),
    metadatas=[{"source": "policy.txt", "chunk": i} for i in range(len(chunks))],
)
print("\n4) Chunks stored in vector DB:", collection.count())

# %% ------------------------------------------------------------------
# 5. RETRIEVAL PIPELINE - query -> embed -> top-k search
# ---------------------------------------------------------------------
def retrieve(question, k=2):
    q_vec = model.encode(question).tolist()          # SAME model as the documents
    res = collection.query(query_embeddings=[q_vec], n_results=k)
    return list(zip(res["documents"][0], res["distances"][0]))

question = "Can I get my money back?"
print("\n5) Retrieved for:", question)
for text, dist in retrieve(question):
    print(f"   distance={dist:.2f} | {text[:70]}...")

# %% ------------------------------------------------------------------
# 6. SIMPLE RAG - retrieve -> augment prompt -> generate
# ---------------------------------------------------------------------
def build_prompt(question, context_chunks):
    context = "\n".join(f"- {c}" for c in context_chunks)
    return (
        "Answer ONLY from the context below. "
        "If the answer is not there, say you don't know.\n\n"
        f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"
    )

def generate(prompt):
    """Uses OpenAI if a key is set; otherwise just shows the augmented prompt."""
    if os.getenv("OPENAI_API_KEY"):
        from openai import OpenAI
        r = OpenAI().chat.completions.create(
            model="gpt-4o-mini", messages=[{"role": "user", "content": prompt}])
        return r.choices[0].message.content
    return "[No API key set - this is the prompt the LLM would receive]\n" + prompt

def rag(question, k=2):
    top = [text for text, _ in retrieve(question, k)]
    return generate(build_prompt(question, top))

print("\n6) RAG answer:\n", rag("How long do refunds take?"))

# %% ------------------------------------------------------------------
# 7. LOCAL vs MANAGED EMBEDDINGS
# ---------------------------------------------------------------------
# Local: free per call, private, runs on your machine (what we used above).
# Managed: no hardware to run, pay per token, data is sent to the provider.
if os.getenv("OPENAI_API_KEY"):
    from openai import OpenAI
    r = OpenAI().embeddings.create(model="text-embedding-3-small",
                                   input="How do I get a refund?")
    print("\n7) Managed embedding dims:", len(r.data[0].embedding))  # 1536
else:
    print("\n7) Set OPENAI_API_KEY to compare: local=384 dims vs managed=1536 dims")
print("   RULE: never mix models - index and query must use the SAME embedding model.")