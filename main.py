import requests
from send_email import send_email

# API key for news(newsapi.org)
api_key = "87fd5f6fde0b4fbdbaf1e5c2f646c4e4"
url = "https://newsapi.org/v2/everything?q=tesla&from=2024-11-14&sortBy=publishedAt&apiKey=87fd5f6fde0b4fbdbaf1e5c2f646c4e4"
# Make request
request = requests.get(url)
# Get a dic with data
content = request.json()
# Access the article title and description
body = ""
for article in (content["articles"]):
    # Checks for the title which are not None object
    if article["title"] is not None:
        body = body + article["title"] + "\n" + article["description"] + 2*"\n"

body = body.encode("utf-8")
send_email(message=body)
