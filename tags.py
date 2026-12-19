def normalize_tag(text):
    tag = text.strip().lower()
    if not tag:
        raise ValueError("Tag cannot be empty")
    return tag
