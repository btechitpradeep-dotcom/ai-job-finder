RESUME_KEYWORDS = [
    "it support",
    "service desk",
    "technical support",
    "desktop support",
    "active directory",
    "servicenow",
    "azure",
    "windows",
    "mac",
    "jamf",
    "vpn",
    "it administrator",
    "infrastructure support"
]

import requests
from bs4 import BeautifulSoup

URL = "https://www.linkedin.com/jobs/search/?keywords=software%20engineer&location=India"

headers = {
    "User-Agent": "Mozilla/5.0"
}

page = requests.get(URL, headers=headers)
soup = BeautifulSoup(page.text, "html.parser")

jobs = soup.find_all("a", class_="base-card__full-link")

results = []

for job in jobs[:10]:
    link = job.get("href")
    title = job.text.strip()
    results.append(f"{title}\n{link}\n")

print("\n".join(results))
