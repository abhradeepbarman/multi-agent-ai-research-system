from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
from dotenv import load_dotenv
from rich import print

load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query: str) -> str:
  """Search the web for the recent & reliable information on a topic. Return Titles, URLs, and Snippets."""
  response = tavily.search(query=query, max_results=5)

  out = []

  for result in response['results']:
    out.append(
      f"Title: {result['title']}\nURL: {result['url']}\nSnippet: {result['content']}\n"
    )

  return "\n------\n".join(out);


@tool
def scrape_webpage(url: str) -> str:
  """Scrape and return clean text content from a given URL for deeper reading"""
  try:
    response = requests.get(url, timeout=8, headers={'User-Agent': 'Mozilla/5.0'})
    soup = BeautifulSoup(response.text, 'html.parser')
    
    for tag in soup(['script', 'style', 'header', 'footer', 'nav', 'aside']):
        tag.decompose()

    return soup.get_text(separator=' ', strip=True)[:3000]
  except Exception as e:
    return f"Error scraping {url}: {str(e)}"
