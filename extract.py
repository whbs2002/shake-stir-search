# Extract recipe data from downloaded html files

import os
import bs4
import json
from constants import BASIC_INGREDIENTS

def extract_ingredients(soup):
    ''' Extracts ingredients from a BeautifulSoup object of a recipe page'''
    ingr_tag = 'structured-ingredients__list text-passage'
    ingr_name = 'data-ingredient-name'
    ingredients = []
    for ul in soup.find_all('ul',class_=ingr_tag):
        for li in ul.find_all('li'):
            name_tag = li.find('span',attrs={ingr_name:True})
            if name_tag:
                name = name_tag.text.strip().lower()
                # Filtering to only include basic ingredients (stored as basic ingredients)
                for basic in BASIC_INGREDIENTS:
                    if basic in name:
                        ingredients.append(basic)
    return ingredients

def extract_name(soup):
    ''' Extracts the name of the recipe from a BeautifulSoup object of a recipe page'''
    title_tag = 'heading__title'
    title = soup.find('h1',class_=title_tag)
    if title:
        return title.text.strip()
    return None

def extract_url(soup):
    ''' Extracts the canonical URL of the recipe from a BeautifulSoup object of a recipe page'''
    link = soup.find('link', rel='canonical')
    if link:
        return link['href']
    return None

def extract(soup):
    ''' Extracts all relevant information from a BeautifulSoup object of a recipe page'''
    return {
        'name': extract_name(soup),
        'ingredients': extract_ingredients(soup),
        'url': extract_url(soup)
    }

def export(recipes):
    '''
    Writes a json file of all recipes with the following fields:
    - name
    - Ingredients
    - url
    '''
    with open('data/recipes.json', 'w') as f:
        json.dump(recipes, f, indent=4)

def process_files():
    ''' Processes all downloaded HTML files and extracts recipe information '''
    recipes = []
    for i in range(1593):
        file = 'pages/' + str(i) + '.html'
        fp = open(file,'r')
        soup = bs4.BeautifulSoup(fp, 'html.parser')
        recipes.append(extract(soup))
    export(recipes)
    

process_files()
