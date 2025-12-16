import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()  # THIS LINE IS IMPORTANT

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def get_market_info(query):
    response = client.search(
        query=query,
        max_results=5
    )

    results = []
    for item in response.get("results", []):
        results.append(item.get("content", ""))

    return "\n".join(results)
