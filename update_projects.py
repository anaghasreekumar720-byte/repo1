import json
import os

import requests

USERNAME = "anaghasreekumar720-byte"

url = f"https://api.github.com/users/{USERNAME}/repos"

response = requests.get(url)
repos = response.json()

projects = []

for repo in repos:
    projects.append({
        "name": repo["name"],
        "description": repo["description"] or "No description",
        "url": repo["html_url"]
    })

with open("projects.json", "w") as f:
    json.dump(projects, f, indent=2)

print("projects.json updated successfully!")