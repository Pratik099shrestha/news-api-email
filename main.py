import requests
from send_email import send_email

topic = "football"
# API key for news(newsapi.org)
api_key = "87fd5f6fde0b4fbdbaf1e5c2f646c4e4"
url = f"https://newsapi.org/v2/everything?" \
      f"q={topic}&from=2024-11-14&" \
      f"sortBy=publishedAt&" \
      f"apiKey={api_key}&" \
      f"language=en"

# Make request
request = requests.get(url)
content = request.json()

# Access the article title, description and url
body = "Here is your daily news update:\n\n"
for article in content.get("articles", [])[:20]:
    title = article.get("title", "No Title Provided")
    description = article.get("description", "No Description Available")
    url = article.get("url", "No URL Available")
    body += f"{title}\n{description}\n{url}\n\n"

# Encode the body to handle any special characters
body = body.encode("utf-8")

# Send the email
send_email(message=body)
