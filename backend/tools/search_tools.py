"""Web search tool."""
import logging
from typing import List, Dict

logger = logging.getLogger(__name__)


class SearchToolError(Exception):
    """Search tool error."""
    pass


class SearchTool:
    """Web search tool using DuckDuckGo."""
    
    @staticmethod
    def search(query: str, num_results: int = 5) -> List[Dict]:
        """
        Search the web.
        
        Args:
            query: Search query
            num_results: Number of results
            
        Returns:
            List of search results
        """
        try:
            from duckduckgo_search import DDGS
            
            results = []
            with DDGS() as ddgs:
                for result in ddgs.text(query, max_results=num_results):
                    results.append({
                        'title': result.get('title'),
                        'link': result.get('href'),
                        'snippet': result.get('body')
                    })
            
            logger.info(f"✓ Search completed: {query}")
            return results
        except Exception as e:
            logger.error(f"Search error: {e}")
            raise SearchToolError(f"Search failed: {e}")
    
    @staticmethod
    def scrape_page(url: str) -> str:
        """Scrape page content."""
        try:
            import requests
            from bs4 import BeautifulSoup
            
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            # Remove script and style elements
            for script in soup(['script', 'style']):
                script.decompose()
            
            text = soup.get_text()
            logger.info(f"✓ Page scraped: {url}")
            return text
        except Exception as e:
            logger.error(f"Scrape error: {e}")
            raise SearchToolError(f"Scrape failed: {e}")
