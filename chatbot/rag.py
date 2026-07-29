import os
import pickle
from pathlib import Path

import faiss
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

DATA_FOLDER = "data"
VECTOR_FOLDER = "vector_store"

INDEX_FILE = os.path.join(VECTOR_FOLDER, "healthcare.index")
TEXT_FILE = os.path.join(VECTOR_FOLDER, "chunks.pkl")

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

embedding_model = SentenceTransformer("all-MiniLM-L6-v2")


def read_pdf(pdf_path):
    text = ""

    reader = PdfReader(pdf_path)

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def chunk_text(text):

    chunks = []

    start = 0

    while start < len(text):

        end = start + CHUNK_SIZE

        chunk = text[start:end]

        chunks.append(chunk)

        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks


def build_vector_database():

    Path(VECTOR_FOLDER).mkdir(exist_ok=True)

    all_chunks = []

    for filename in os.listdir(DATA_FOLDER):

        if filename.endswith(".pdf"):

            pdf_path = os.path.join(DATA_FOLDER, filename)

            text = read_pdf(pdf_path)

            chunks = chunk_text(text)

            for chunk in chunks:

                all_chunks.append(
                    {
                        "text": chunk,
                        "source": filename
                    }
                )

    embeddings = embedding_model.encode(
        [c["text"] for c in all_chunks]
    )

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    faiss.write_index(index, INDEX_FILE)

    with open(TEXT_FILE, "wb") as f:
        pickle.dump(all_chunks, f)

    print("Vector database created successfully!")
    print(f"Total Chunks: {len(all_chunks)}")


def retrieve_context(query, top_k=3):

    index = faiss.read_index(INDEX_FILE)

    with open(TEXT_FILE, "rb") as f:
        chunks = pickle.load(f)

    query_embedding = embedding_model.encode([query])

    distances, indices = index.search(query_embedding, top_k)

    context = []

    sources = []

    for idx in indices[0]:

        context.append(chunks[idx]["text"])

        if chunks[idx]["source"] not in sources:
            sources.append(chunks[idx]["source"])

    return "\n\n".join(context), sources