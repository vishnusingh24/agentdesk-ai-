import os
from openai import OpenAI
from dotenv import load_dotenv

from agents.csv_agent import run_csv_agent
from agents.pdf_agent import run_pdf_agent
from agents.web_agent import run_web_agent
from agents.calculator_agent import run_calculator_agent
from agents.memory_agent import get_memory_context
from agents.reflection_agent import should_retry, improve_query

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

MODEL_NAME = "openai/gpt-4o-mini"


def execute_single_task(agent, query, csv_df=None, pdf_vectorstore=None):
    if agent == "csv":
        return run_csv_agent(query, csv_df)

    elif agent == "pdf":
        return run_pdf_agent(query, pdf_vectorstore)

    elif agent == "web":
        return run_web_agent(query)

    elif agent == "calculator":
        return run_calculator_agent(query)

    elif agent == "llm":
        memory_context = get_memory_context()

        completion = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": f"""
Memory Context:
{memory_context}

User Request:
{query}

Answer using memory if relevant.
"""
                }
            ]
        )

        return completion.choices[0].message.content

    return "Unknown agent."


def execute_plan(plan, user_query, csv_df=None, pdf_vectorstore=None):
    results = []
    memory_context = get_memory_context()

    for task in plan["tasks"]:
        agent = task["agent"]
        query = task["query"]

        result = execute_single_task(
            agent,
            query,
            csv_df,
            pdf_vectorstore
        )

        # Reflection retry
        if should_retry(result):
            improved_query = improve_query(agent, query)

            result = execute_single_task(
                agent,
                improved_query,
                csv_df,
                pdf_vectorstore
            )

        results.append({
            "agent": agent,
            "query": query,
            "result": result
        })

    # Multi-agent synthesis
    if plan.get("final_synthesis", False):
        synthesis_prompt = f"""
Memory Context:
{memory_context}

User request:
{user_query}

Agent results:
{results}

Combine everything into one final response.
"""

        completion = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": synthesis_prompt
                }
            ]
        )

        return completion.choices[0].message.content

    # Single-agent clean output
    if len(results) == 1:
        single_result = results[0]["result"]

        if isinstance(single_result, dict):
            if "content" in single_result:
                return single_result["content"]

        return str(single_result)

    return str(results)