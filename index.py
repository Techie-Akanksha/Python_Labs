
text = [
    "Hello, I'm from a large city.",
    "I'm very confident in my ability to face challenges in every area of life.",
    "I'm a very happy and lucky person.",
    "I'm attracting a richer, happier, and more successful life for myself."
]

def chunk_text(text, chunk_size=5, overlap=2):
    words = " ".join(text).split()
    chunks = []
    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk = words[start:end]
        chunks.append(" ".join(chunk))
        start += chunk_size - overlap

    return chunks

all_chunks = chunk_text(text)

print("Text chunks length:", len(all_chunks))

for i, chunk in enumerate(all_chunks, start=1):
    print(f"Chunk {i}: {chunk}")
