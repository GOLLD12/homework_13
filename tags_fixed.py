def normalize_tag(text):
    result = text.strip().lower()
    if not result:
        raise ValueError('Tag cannot be empty')
    return result
