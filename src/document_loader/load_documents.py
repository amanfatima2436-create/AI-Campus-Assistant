from pathlib import Path
from src.preprocessing.preprocess_text import clean_text

documents_path = Path("documents/sample_documents")

for file_path in documents_path.glob("*.txt"):
    print(f"\nReading: {file_path.name}")

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()

    cleaned_content = clean_text(content)

    print(cleaned_content)