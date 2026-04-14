import httpx
import os
from llm import get_llm_response
from dotenv import load_dotenv

load_dotenv()

SERPAPI_KEY = os.getenv("SERPAPI_KEY", "")

async def search_web(query: str):
    """Search the web using SerpAPI (or fallback to LLM knowledge)"""
    if SERPAPI_KEY:
        try:
            async with httpx.AsyncClient() as client:
                resp = await client.get(
                    "https://serpapi.com/search",
                    params={
                        "q": query,
                        "api_key": SERPAPI_KEY,
                        "num": 3
                    },
                    timeout=10
                )
                results = resp.json()
                snippets = []

                # extract answer box if available
                if "answer_box" in results:
                    box = results["answer_box"]
                    snippets.append(box.get("answer") or box.get("snippet", ""))

                # extract organic results
                for r in results.get("organic_results", [])[:3]:
                    snippets.append(f"{r.get('title','')}: {r.get('snippet','')}")

                if snippets:
                    context = "\n".join(snippets)
                    prompt = f"Based on these search results, answer the user's question: '{query}'\n\nResults:\n{context}\n\nGive a short, direct answer."
                    reply = get_llm_response(prompt)
                    return reply, {"source": "web", "snippets": snippets[:3]}

        except Exception as e:
            pass

    # fallback: use LLM knowledge directly
    reply = get_llm_response(f"Answer this question with your best knowledge: {query}")
    return reply, {"source": "llm_knowledge"}


async def compare_products(query: str):
    """Compare two or more products using LLM reasoning"""
    prompt = f"""The user wants to compare products. Their query: "{query}"

Please:
1. Identify the products being compared
2. List top 3 differences
3. Give a clear winner with reasoning
4. End with a one-line recommendation

Be specific and practical."""

    reply = get_llm_response(prompt, mode="product")
    return reply, {"type": "product_comparison"}
