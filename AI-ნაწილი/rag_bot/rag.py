from documents import DOCUMENTS
from search import client, find_chunks


def split_text(text, size=60):
    words = text.split()
    chunks = []

    for i in range(0, len(words), size):
        chunk = " ".join(words[i:i + size])
        chunks.append(chunk)

    return chunks

def build_chunks():
    chunks = []

    for doc in DOCUMENTS:
        parts = split_text(doc["text"])

        for part in parts:
            chunks.append({
                "source": doc["title"],
                "text": part
            })

    return chunks

def make_prompt(question, found):
    prompt = "Context:\n"

    for item in found:
        prompt += f"Source: {item['source']}\n"
        prompt += item["text"] + "\n\n"

    prompt += f"Question: {question}"

    return prompt

def answer(question, chunks):
    found = find_chunks(question, chunks)
    prompt = make_prompt(question, found)

    response = client.responses.create(
        model="gpt-6-luna",
        instructions="უპასუხე ქართულად, გამოიყენე მხოლოდ მოცემული კონტექსტი, თუ პასუხი კონტექსტში არ არის თქვი, რომ ინფორმაცია არ მოიძებნა. მიუთითე ინფორმაციის წყარო.",
        input=prompt
    )

    return response.output_text