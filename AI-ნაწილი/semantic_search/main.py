from embeddings import cosine_similarity, get_embeddings
from search import semantic_search

query = input("What are you looking for? ")

results = semantic_search(query)

print("\nSearch Results:")

for product in results:
    print("\nProduct:", product["name"])
    print("Description:", product["description"])
    print("Similarity:", round(product["score"], 4))