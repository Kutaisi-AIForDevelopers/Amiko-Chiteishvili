import json
import os

from embeddings import cosine_similarity, get_embeddings
from products import PRODUCTS


def build_index():
    texts = []
    for product in PRODUCTS:
        texts.append(f"{product['name']}. {product['description']}")

    vectors = get_embeddings(texts)

    index = {}
    for product, vector in zip(PRODUCTS, vectors):
        index[product["id"]] = vector
    return index

def load_index():
    if os.path.exists("vectors.json"):
        with open("vectors.json", encoding="utf-8") as file:
            return json.load(file)

    index = build_index()
    if index:
        with open("vectors.json", "w", encoding="utf-8") as file:
            json.dump(index, file)
    return index


def semantic_search(query, limit=3):
    index = load_index()
    query_vector = get_embeddings([query])[0]
    results = []

    for product in PRODUCTS:
        product_id = product["id"]
        product_vector = index[product_id]
        score = cosine_similarity(query_vector, product_vector)
        result = product.copy()
        result["score"] = score
        results.append(result)

    def get_score(item):
        return item["score"]

    results.sort(key=get_score, reverse=True)

    return results[:limit]