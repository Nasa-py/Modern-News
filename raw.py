import os
import requests
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
Api = os.getenv('API_Key')

# Ask user for topic
topic = input("Enter a topic to search news about: ")

# Use the 'everything' endpoint for topic search
url = f"https://newsapi.org/v2/everything?q={topic}&language=en&sortBy=publishedAt&apiKey={Api}"

# Make API request
response = requests.get(url)
data = response.json()

# Check and display results
if data.get('status') != 'ok' or not data.get('articles'):
    print("No headlines found for this topic.")
else:
    for article in data['articles']:
        print(f"\nTitle: {article.get('title')}")
        print(f"Source: {article['source'].get('name')}")
        print(f"URL: {article.get('url')}")
