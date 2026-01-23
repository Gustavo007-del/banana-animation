#!/usr/bin/env python3
"""
Single Site Scraper - Deterministic execution script
Part of the 3-layer agent architecture

This script scrapes a single website and extracts structured information.
It's designed to be reliable, testable, and fast.
"""

import os
import sys
import json
import time
import logging
from typing import Dict, Any, Optional
from urllib.parse import urljoin, urlparse
import requests
from bs4 import BeautifulSoup

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SingleSiteScraper:
    def __init__(self, timeout: int = 30, delay: float = 1.0):
        """
        Initialize the scraper with configurable parameters.
        
        Args:
            timeout: Request timeout in seconds
            delay: Delay between requests to avoid rate limiting
        """
        self.timeout = timeout
        self.delay = delay
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def scrape_url(self, url: str) -> Dict[str, Any]:
        """
        Scrape a single URL and extract structured information.
        
        Args:
            url: The URL to scrape
            
        Returns:
            Dictionary containing scraped data and metadata
        """
        try:
            logger.info(f"Scraping URL: {url}")
            
            # Validate URL
            parsed_url = urlparse(url)
            if not parsed_url.scheme or not parsed_url.netloc:
                raise ValueError(f"Invalid URL: {url}")
            
            # Make request with retry logic
            response = self._make_request(url)
            
            # Parse HTML
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Extract structured information
            data = {
                'url': url,
                'status_code': response.status_code,
                'title': self._extract_title(soup),
                'meta_description': self._extract_meta_description(soup),
                'headings': self._extract_headings(soup),
                'links': self._extract_links(soup, url),
                'text_content': self._extract_text_content(soup),
                'scraped_at': time.strftime('%Y-%m-%d %H:%M:%S'),
                'success': True
            }
            
            logger.info(f"Successfully scraped {url}")
            return data
            
        except Exception as e:
            logger.error(f"Error scraping {url}: {str(e)}")
            return {
                'url': url,
                'error': str(e),
                'success': False,
                'scraped_at': time.strftime('%Y-%m-%d %H:%M:%S')
            }
    
    def _make_request(self, url: str) -> requests.Response:
        """Make HTTP request with error handling."""
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            return response
        except requests.exceptions.RequestException as e:
            raise Exception(f"Request failed: {str(e)}")
    
    def _extract_title(self, soup: BeautifulSoup) -> str:
        """Extract page title."""
        title_tag = soup.find('title')
        return title_tag.get_text().strip() if title_tag else ""
    
    def _extract_meta_description(self, soup: BeautifulSoup) -> str:
        """Extract meta description."""
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        return meta_desc.get('content', '') if meta_desc else ""
    
    def _extract_headings(self, soup: BeautifulSoup) -> Dict[str, list]:
        """Extract all heading tags."""
        headings = {}
        for level in range(1, 7):
            tags = soup.find_all(f'h{level}')
            headings[f'h{level}'] = [tag.get_text().strip() for tag in tags]
        return headings
    
    def _extract_links(self, soup: BeautifulSoup, base_url: str) -> list:
        """Extract all links with absolute URLs."""
        links = []
        for a_tag in soup.find_all('a', href=True):
            href = a_tag['href']
            absolute_url = urljoin(base_url, href)
            links.append({
                'text': a_tag.get_text().strip(),
                'url': absolute_url
            })
        return links
    
    def _extract_text_content(self, soup: BeautifulSoup) -> str:
        """Extract main text content."""
        # Remove script and style elements
        for script in soup(["script", "style"]):
            script.decompose()
        
        # Get text from main content areas
        content_tags = soup.find_all(['p', 'div', 'article', 'main'])
        text_parts = []
        
        for tag in content_tags:
            text = tag.get_text().strip()
            if len(text) > 50:  # Filter out short fragments
                text_parts.append(text)
        
        return ' '.join(text_parts)[:2000]  # Limit to 2000 characters

def main():
    """Main function for command-line usage."""
    if len(sys.argv) != 2:
        print("Usage: python scrape_single_site.py <url>")
        sys.exit(1)
    
    url = sys.argv[1]
    scraper = SingleSiteScraper()
    result = scraper.scrape_url(url)
    
    # Output result as JSON
    print(json.dumps(result, indent=2))
    
    # Exit with appropriate code
    sys.exit(0 if result['success'] else 1)

if __name__ == "__main__":
    main()
