import requests

url = "https://official-joke-api.appspot.com/random_joke"

response = requests.get(url)

data = response.json()

print("\nRandom Joke\n")

print("Setup:", data["setup"])
print("Punchline:", data["punchline"])