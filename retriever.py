from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

def build_index(chunks):
    texts = [chunk['text'] for chunk in chunks]
    embeddings = model.encode(texts)
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(np.array(embeddings))
    return index, chunks

def query_index(index, chunks, query, k=3):
    query_vec = model.encode([query])
    _, indices = index.search(np.array(query_vec), k)
    return [chunks[i] for i in indices[0]]

