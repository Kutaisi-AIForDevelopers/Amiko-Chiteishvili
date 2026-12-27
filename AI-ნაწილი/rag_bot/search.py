# მზა ფაილი: აქ არაფერი იცვლება. ძიება გუშინდელი პრინციპით მუშაობს.

import math
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def get_embeddings(texts):
    response = client.embeddings.create(model="text-embedding-3-small", input=texts)
    vectors = []
    for item in response.data:
        vectors.append(item.embedding)
    return vectors


def cosine_similarity(a, b):
    dot = 0
    sum_a = 0
    sum_b = 0
    for i in range(len(a)):
        dot += a[i] * b[i]
        sum_a += a[i] * a[i]
        sum_b += b[i] * b[i]
    return dot / (math.sqrt(sum_a) * math.sqrt(sum_b))


def get_score(item):
    return item["score"]


def find_chunks(question, chunks, limit=3):
    # ნაჭრების ვექტორებს მხოლოდ პირველ გამოძახებაზე ითვლის
    if "vector" not in chunks[0]:
        texts = []
        for chunk in chunks:
            texts.append(chunk["text"])
        vectors = get_embeddings(texts)
        for i in range(len(chunks)):
            chunks[i]["vector"] = vectors[i]

    question_vector = get_embeddings([question])[0]
    results = []
    for chunk in chunks:
        score = cosine_similarity(question_vector, chunk["vector"])
        results.append({"score": score, "source": chunk["source"], "text": chunk["text"]})
    results.sort(key=get_score, reverse=True)
    return results[:limit]
