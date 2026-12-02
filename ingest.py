import json, os
from pypdf import PdfReader
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

def split_text(text, size=1000, overlap=150):
    chunks, i = [], 0
    while i < len(text):
        chunks.append(text[i:i + size])
        i += size - overlap
    return chunks

records = []
for name in os.listdir("data"):
    if not name.lower().endswith(".pdf"):
        continue
    reader = PdfReader(os.path.join("data", name))
    for page_num, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        for chunk in split_text(text):
            if chunk.strip():
                records.append({"source": name, "page": page_num, "text": chunk})
    print("Прочитан:", name)

print("Всего фрагментов:", len(records))
for i in range(0, len(records), 100):
    batch = records[i:i + 100]
    resp = client.embeddings.create(
        model="text-embedding-3-small",
        input=[r["text"] for r in batch],
    )
    for r, e in zip(batch, resp.data):
        r["embedding"] = e.embedding
    print("Готово:", min(i + 100, len(records)))

with open("store.json", "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False)
print("Сохранено в store.json")