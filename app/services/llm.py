from openai import OpenAI
from app.core.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)

def llm_call(messages):
    """
    messages: list of dicts like
    [
        {"role": "system, "content":"you are helpful"},
        {"role": "user", "content":"Explain AI"}
    ]
    """

    try:
        res = client.responses.create(
            model=settings.MODEL,
            input=messages,
            max_output_tokens=500,
            timeout=settings.TIMEOUT,
        )

        return res.output_text
    except Exception as e:
        return f"LLM error ({type(e).__name__}): {str(e)}"


    
