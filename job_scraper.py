import requests
from bs4 import BeautifulSoup

URL = "https://www.linkedin.com/jobs/search/?keywords=it%20support&location=Germany"

headers = {
    "User-Agent": "Mozilla/5.0"
}

RESUME_KEYWORDS = [
    "it support",
    "service desk",
    "technical support",
    "desktop support",
    "it administrator",
    "infrastructure",
    "servicenow",
    "active directory",
    "azure",
    "windows",
    "mac",
    "jamf",
    "vpn",
]

def job_matches_resume(title):
    title = title.lower()

    for keyword in RESUME_KEYWORDS:
        if keyword in title:
            return True

    return False


def scrape_jobs():

    page = requests.get(URL, headers=headers)

    soup = BeautifulSoup(page.text, "html.parser")

    jobs = soup.find_all("a", class_="base-card__full-link")

    results = []

    for job in jobs[:30]:

        title = job.text.strip()
        link = job.get("href")

        if job_matches_resume(title):

            results.append((title, link))

    print("\n===== MATCHING JOBS =====\n")

    for title, link in results:
        print(title)
        print(link)
        print()


if __name__ == "__main__":
    scrape_jobs()
