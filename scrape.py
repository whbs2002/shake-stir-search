# Various scraping pipelines

import bs4
import requests
import time
import json
import re

LDOTCOM_URLS = ['https://www.liquor.com/sitemap_1.xml']
DELAY = 0
def urls(sitemap_urls):
    '''
    Scrape all URLs from the given sitemap and returns them as a list'''
    urls = []
    for sitemap_url in sitemap_urls:
        response  = requests.get(sitemap_url, headers={
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'
        })
        soup = bs4.BeautifulSoup(response.content, 'xml')
        urls.extend([url.text for url in soup.find_all('loc')])
    return urls

def filter_urls(urls):
    '''Filter out non-recipe URLs'''
    # Use a basic filter for now: only keep URLs that contain 'recipe'
    recipe_urls = [url for url in urls if 'recipe' in url]
    return recipe_urls

def download_html(urls):
    index = 0
    urlfile = open("pages/urls.txt",'w',buffering=1)
    for u in urls:
        u = u.strip()
        page = requests.get(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'})
        html_data = page.text
        file = open("pages/" + str(index) + ".html", "w", buffering=1)
        file.write(html_data)
        file.close()
        urlfile.write(u+'\n')
        index += 1
        #Delay crawling
        time.sleep(DELAY)
    urlfile.close()

u = urls(LDOTCOM_URLS)
u = filter_urls(u)
print(u)
download_html(u)
