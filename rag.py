import json
import numpy as np
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

with open("store.json", encoding="utf-8") as f:
    STORE = json.load(f)
VECTORS = np.array([r["embedding"] for r in STORE])
VECTORS = VECTORS / np.linalg.norm(VECTORS, axis=1, keepdims=True)

SYSTEM_PROMPT = """Сен — Қазақстанның құрылыс нормалары бойынша көмекшісің.
Тек берілген құжат үзінділеріне сүйен. Өзіңнен ештеңе ойлап таппа.
Жауапта құжат атауын, бетін және (үзіндіде көрінсе) тармақ нөмірін көрсет.
Егер үзінділерде жауап жоқ болса, «бұл мәлімет жүктелген құжаттарда жоқ» деп айт.
Пайдаланушы қай тілде жазса, сол тілде жауап бер (қазақша/орысша). Қарапайым және нақты жаз."""

def search(question, k=5):
    e = client.embeddings.create(
        model="text-embedding-3-small", input=question
    ).data[0].embedding
    q = np.array(e)
    q = q / np.linalg.norm(q)
    scores = VECTORS @ q
    top = np.argsort(scores)[::-1][:k]
    return [STORE[i] for i in top]

def ask(question):
    hits = search(question)
    context = "\n\n".join(
        f"[{h['source']}, бет {h['page']}]\n{h['text']}" for h in hits
    )
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Үзінділер:\n{context}\n\nСұрақ: {question}"},
        ],
    )
    return resp.choices[0].message.content, hits 