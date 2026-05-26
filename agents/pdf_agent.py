import os
from openai import OpenAI
from dotenv import load_dotenv
from tools.pdf_tool import query_pdf

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

MODEL_NAME = "openai/gpt-4o-mini"


def run_pdf_agent(query, pdf_vectorstore):
    if pdf_vectorstore is None:
        return "No PDF uploaded."

    pdf_context = query_pdf(pdf_vectorstore, query)

    completion = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": f"""
Answer using this PDF context:

{pdf_context}

Question:
{query}
"""
            }
        ]
    )

    return completion.choices[0].message.content