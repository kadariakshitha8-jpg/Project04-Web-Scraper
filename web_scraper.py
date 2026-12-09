
import requests
from bs4 import BeautifulSoup
import json

print("Welcome to Web Scraper!")

url = "https://quotes.toscrape.com/"

try:
    # Send HTTP request
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    print("Website connected successfully!")

    # Inspect HTML
    soup = BeautifulSoup(response.text, "html.parser")

    quotes = []

    # Extract quotes and authors
    for item in soup.find_all("div", class_="quote"):
        quote = item.find("span", class_="text").text
        author = item.find("small", class_="author").text

        quotes.append({
            "quote": quote,
            "author": author
        })

    # Save data in JSON file
    with open("headlines.json", "w", encoding="utf-8") as file:
        json.dump(quotes, file, indent=4, ensure_ascii=False)

    print("Scraping completed successfully!")
    print("Total quotes collected:", len(quotes))
    print("Data saved in headlines.json")

except requests.exceptions.RequestException as e:
    print("Connection error:", e)

except Exception as e:
    print("Error:", e)
