import requests
import config
from utils.logger import setup_logger
from typing import List, Dict, Any

logger = setup_logger(__name__)

class SerpAPIClient:
    """
    Wrapper for SerpAPI - Google search results.
    """
    
    def __init__(self):
        self.api_key = config.SERPAPI_KEY
        self.base_url = "https://serpapi.com/search"
    
    def search(self, query: str, num_results: int = 10, **kwargs) -> List[Dict[str, Any]]:
        """
        Perform a Google search via SerpAPI.
        
        Args:
            query: Search query string
            num_results: Number of results to return
            **kwargs: Additional parameters (gl, hl, location, etc.)
        
        Returns:
            List of organic search results with title, link, snippet
        """
        if not self.api_key:
            logger.error("SerpAPI key not configured")
            return []
        
        params = {
            "q": query,
            "api_key": self.api_key,
            "num": num_results,
            "engine": "google",
            **kwargs
        }
        
        try:
            response = requests.get(self.base_url, params=params, timeout=30)
            response.raise_for_status()
            data = response.json()
            
            organic_results = data.get('organic_results', [])
            logger.info(f"SerpAPI search '{query}' returned {len(organic_results)} results")
            
            return organic_results
        
        except requests.exceptions.RequestException as e:
            logger.error(f"SerpAPI request failed: {str(e)}")
            return []
        except Exception as e:
            logger.error(f"Unexpected error in SerpAPI search: {str(e)}")
            return []
    
    def search_linkedin(self, person_name: str, company: str = "") -> str:
        """
        Search for a person's LinkedIn profile URL.
        
        Args:
            person_name: Full name of the person
            company: Company name (optional, improves accuracy)
        
        Returns:
            LinkedIn profile URL or empty string if not found
        """
        query = f'"{person_name}"'
        if company:
            query += f' "{company}"'
        query += ' site:linkedin.com'
        
        results = self.search(query, num_results=3)
        
        for result in results:
            link = result.get('link', '')
            if 'linkedin.com/in/' in link:
                logger.info(f"Found LinkedIn profile: {link}")
                return link
        
        logger.warning(f"No LinkedIn profile found for {person_name}")
        return ""
    
    def search_news(self, company: str, keywords: str = "funding news") -> List[Dict[str, Any]]:
        """
        Search for recent news about a company.
        """
        query = f'"{company}" {keywords}'
        return self.search(query, num_results=5)
    
    def search_posts(self, person_name: str, platforms: str = "site:linkedin.com/posts OR site:twitter.com") -> List[Dict[str, Any]]:
        """
        Search for recent social media posts.
        """
        query = f'"{person_name}" {platforms}'
        return self.search(query, num_results=5)


# Global instance
serp_client = SerpAPIClient()
