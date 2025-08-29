import openai
from ..core.config import settings

openai.api_key = settings.openai_api_key

def complete(system: str, user: str, model: str = "gpt-4o-mini", max_tokens: int = 600):
    messages = [{"role":"system","content":system},{"role":"user","content":user}]
    resp = openai.ChatCompletion.create(model=model, messages=messages, max_tokens=max_tokens, temperature=0.4)
    choices = resp.get("choices", [])
    if choices:
        return choices[0].get("message", {}).get("content", "")
    return ""
