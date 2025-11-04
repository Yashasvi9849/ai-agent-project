"""
Web search tool using DuckDuckGo
"""
from duckduckgo_search import DDGS

def web_search(query, max_results=5):
    """
    Search the web and return results
    
    Args:
        query: Search query string
        max_results: Number of results to return (default 5)
    
    Returns:
        List of search results with title, url, snippet
    """
    try:
        ddgs = DDGS()
        results = ddgs.text(query, max_results=max_results)
        
        # Format results
        formatted_results = []
        for result in results:
            formatted_results.append({
                "title": result.get("title", ""),
                "url": result.get("href", ""),
                "snippet": result.get("body", "")
            })
        
        return formatted_results
    
    except Exception as e:
        return [{"error": f"Search failed: {str(e)}"}]


# Tool definition for OpenAI function calling
WEB_SEARCH_TOOL = {
    "type": "function",
    "function": {
        "name": "web_search",
        "description": "Search the web for current information. Use this when you need up-to-date facts or recent events.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query"
                },
                "max_results": {
                    "type": "integer",
                    "description": "Number of results (default 5)",
                    "default": 5
                }
            },
            "required": ["query"]
        }
    }
}
