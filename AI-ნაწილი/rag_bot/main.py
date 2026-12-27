from documents import DOCUMENTS
from rag import answer, build_chunks, make_prompt, split_text
from search import find_chunks
from rag import answer, build_chunks

chunks = build_chunks()

while True:
    question = input("კითხვა: ")

    if question.lower() == "exit":
        break

    result = answer(question, chunks)
    print(result)
