import os
import json
from openai import OpenAI
from dotenv import load_dotenv
from agents.memory_agent import get_memory_context

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

MODEL_NAME = "openai/gpt-4o-mini"


def heuristic_route(query):
    q = query.lower()

    csv_keywords = [
        "sales", "revenue", "customer", "country",
        "city", "state", "territory", "product",
        "csv", "excel", "top", "bottom", "strongest"
    ]

    pdf_keywords = [
        "pdf", "document", "summarize pdf",
        "explain document"
    ]

    web_keywords = [
        "latest", "current", "today", "news", "live"
    ]

    calc_keywords = [
        "calculate", "sum", "multiply", "divide", "+", "-", "*", "/"
    ]

    memory_keywords = [
        "before", "previous", "earlier", "history", "remember"
    ]

    if any(k in q for k in memory_keywords):
        return {
            "tasks": [{"agent": "llm", "query": query}],
            "final_synthesis": True
        }

    if any(k in q for k in calc_keywords):
        return {
            "tasks": [{"agent": "calculator", "query": query}],
            "final_synthesis": False
        }

    if any(k in q for k in pdf_keywords):
        return {
            "tasks": [{"agent": "pdf", "query": query}],
            "final_synthesis": False
        }

    if any(k in q for k in web_keywords):
        return {
            "tasks": [{"agent": "web", "query": query}],
            "final_synthesis": False
        }

    if any(k in q for k in csv_keywords):
        return {
            "tasks": [{"agent": "csv", "query": query}],
            "final_synthesis": False
        }

    return None


def plan_tasks(user_query):
    user_query = user_query.strip()

    # fast deterministic routing first
    quick_route = heuristic_route(user_query)
    if quick_route:
        return quick_route

    memory_context = get_memory_context()

    prompt = f"""
You are a routing agent.

Decide MINIMUM required agents.

Available:
- csv
- pdf
- web
- calculator
- llm

Rules:
- Use specialized agents whenever possible
- Use multiple agents ONLY for explicit comparisons
- Memory/history questions → llm
- NEVER return empty tasks
- Return JSON only

Memory:
{memory_context[:1500]}

Format:
{{
  "tasks": [
    {{
      "agent": "llm",
      "query": "user query"
    }}
  ],
  "final_synthesis": true
}}

User:
{user_query}
"""

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        content = response.choices[0].message.content.strip()

        if content.startswith("```json"):
            content = content.replace("```json", "").replace("```", "").strip()

        plan = json.loads(content)

        if not plan.get("tasks"):
            raise ValueError("Empty tasks")

        return plan

    except Exception as e:
        print("ROUTER ERROR:", e)

        return {
            "tasks": [
                {
                    "agent": "llm",
                    "query": user_query
                }
            ],
            "final_synthesis": True
        }