"""
Web fetch tool - Downloads and extracts text from websites
"""
import requests
from bs4 import BeautifulSoup


def web_fetch(url, max_chars=5000):
    """
    Fetch a webpage and extract readable text
    
    Args:
        url: The URL to fetch
        max_chars: Maximum characters to return (default 5000)
    
    Returns:
        Dictionary with url, title, and extracted text
    """
    try:
        # Set headers to mimic a browser
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        # Download the page
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # Parse HTML
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "footer", "header"]):
            script.decompose()
        
        # Get page title
        title = soup.title.string if soup.title else "No title"
        
        # Extract text
        text = soup.get_text()
        
        # Clean up text
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        # Limit text length
        if len(text) > max_chars:
            text = text[:max_chars] + "... (truncated)"
        
        return {
            "url": url,
            "title": title,
            "content": text,
            "success": True
        }
    
    except requests.exceptions.Timeout:
        return {
            "url": url,
            "error": "Request timed out",
            "success": False
        }
    
    except requests.exceptions.RequestException as e:
        return {
            "url": url,
            "error": f"Failed to fetch: {str(e)}",
            "success": False
        }
    
    except Exception as e:
        return {
            "url": url,
            "error": f"Error processing page: {str(e)}",
            "success": False
        }


# Tool definition for OpenAI function calling
WEB_FETCH_TOOL = {
    "type": "function",
    "function": {
        "name": "web_fetch",
        "description": "Fetch and read the content of a specific webpage. Use this to read product pages, articles, reviews, or any web content after you have the URL from a search.",
        "parameters": {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "The complete URL to fetch (must start with http:// or https://)"
                },
                "max_chars": {
                    "type": "integer",
                    "description": "Maximum characters to extract (default 5000)",
                    "default": 5000
                }
            },
            "required": ["url"]
        }
    }
}

