def generate_email(content: str) -> str:
    return f"Subject: Outreach\n\n{content}"

def summarize(text: str) -> str:
    return text if len(text) <= 200 else text[:200] + "..."
