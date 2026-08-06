from pathlib import Path


def is_heading(paragraph):
    return len(paragraph.split()) <= 5


MAX_WORDS = 100


def split_large_chunk(chunk):
    words = chunk.split()

    if len(words) <= MAX_WORDS:
        return [chunk]

    smaller_chunks = []

    for i in range(0, len(words), MAX_WORDS):
        smaller_chunk = " ".join(words[i:i + MAX_WORDS])
        smaller_chunks.append(smaller_chunk)

    return smaller_chunks


def split_into_chunks(text):
    paragraphs = text.split("\n\n")

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:
        paragraph = paragraph.strip()

        if not current_chunk:
            current_chunk = paragraph

        else:
            if is_heading(paragraph):
                chunks.extend(split_large_chunk(current_chunk))
                current_chunk = paragraph

            else:
                current_chunk = current_chunk + "\n\n" + paragraph

    if current_chunk:
        chunks.extend(split_large_chunk(current_chunk))

    return chunks


if __name__ == "__main__":
    file_path = Path("documents/sample_documents/admission_guide.txt")

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()

    chunks = split_into_chunks(content)

    for i, chunk in enumerate(chunks, start=1):
        print(f"\nChunk {i}:")
        print(chunk)