from .openai_client import complete

def generate_strategy(audience: str, topic: str, goals: list, days: int = 30):
    sys = "You are a senior content strategist. Create a multi-platform plan in JSON with summary, cadence_per_week, formats, calendar."
    usr = f"Audience: {audience}\nTopic: {topic}\nGoals: {', '.join(goals) if goals else 'engagement'}\nDays: {days}"
    return complete(sys, usr, max_tokens=1200)
