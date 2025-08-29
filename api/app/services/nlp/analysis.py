from .openai_client import complete

def analyze_text(text: str, goal: str | None = None):
    sys = "You are an expert content analyst. Return JSON with keys: tone, format_suggestions, hooks, best_time_IST."
    usr = f"Analyze the following content for goal={goal}:\n---\n{text}\n---\nReturn compact JSON only."
    out = complete(sys, usr, max_tokens=500)
    return out
