def clean_text(text):
    lines = text.splitlines()

    cleaned_lines = []

    for line in lines:
        line = line.strip()
        cleaned_lines.append(line)

    return "\n".join(cleaned_lines)