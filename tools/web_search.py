from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

def web_search_tool(query):
    try:
        result = client.search(
            query=query,
            search_depth="advanced"
        )

        if result["results"]:
            return result["results"][0]["content"]

        return "No search results found."

    except Exception as e:
        return f"Web search failed: {str(e)}"