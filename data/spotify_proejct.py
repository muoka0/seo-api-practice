import requests
import os

API_KEY = os.environ.get('NYT_API_KEY')
url = 'https://api.nytimes.com/svc/search/v2/articlesearch.json'

query = input('Enter search term: ')

params = {
    'q': query,
    'api-key': API_KEY
}

response = requests.get(url, params=params)
print(response.json())