import requests
import json

url = "https://jsonplaceholder.typicode.com/posts"

try:
    response = requests.get(url)
    response.raise_for_status()

    posts = response.json()

    with open("posts.json", "w") as file:
        json.dump(posts, file, indent=4)

    print("Posts fetched successfully!")
    print("Total posts:", len(posts))
    print("Data saved in posts.json")

except requests.exceptions.RequestException as e:
    print("Error:", e)