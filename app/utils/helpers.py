# app/utils/helpers.py
import time
import hashlib

def hash_text(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def current_timestamp() -> int:
    return int(time.time())


def truncate_text(text: str, max_length: int = 500) -> str:
    if len(text) <= max_length:
        return text
    return text[:max_length].rsplit(" ", 1)[0] + "..."