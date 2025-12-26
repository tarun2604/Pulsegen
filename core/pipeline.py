
from crawler.crawler import fetch_page
from processor.structure_parser import extract_structure

def run_pipeline(url):
    html = fetch_page(url)
    return extract_structure(html)
