
import requests
from bs4 import BeautifulSoup

def fetch_page(url):
    res = requests.get(url, timeout=10)
    res.raise_for_status()
    return BeautifulSoup(res.text, "html.parser")
