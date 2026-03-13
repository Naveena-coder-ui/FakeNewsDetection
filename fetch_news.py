import requests

API_KEY = "b5dbd5c5df044e27a7fb0c3e7c5c"

url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={API_KEY}"

response = requests.get(url)

data = response.json()

if data["status"] != "ok":
    print("Error:", data)
else:

    print("\nLive News From Internet\n")

    for article in data["articles"]:
        print(article["title"])