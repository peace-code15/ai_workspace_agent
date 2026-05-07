# Orchestration layer

from app.services.tools import generate_email
from app.services.llm import llm_call
from app.services.retrieval import retrieve

def agent(query: str) -> str:
    try:
        # simple routing
        if "email" in query.lower():
            return generate_email(query)

        context = retrieve(query)

        messages = [
            {"role": "system", "content": "Answer using context if relevant."},
            {"role": "user", "content": f"Context: {context}\n\nQuery: {query}"},
        ]

        return llm_call(messages)

    except Exception as e:
        return f"Agent Error: {str(e)}"