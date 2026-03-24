import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

SEARCH_KEYWORDS = "IT Support"

LOCATIONS = [
    "Remote India",
    "Bangalore",
    "Chennai",
    "Coimbatore",
    "India"
]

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
    "vpn"
]


def job_matches_resume(title):
    title = title.lower()

    for keyword in RESUME_KEYWORDS:
        if keyword in title:
            return True

    return False


# ---------------- LINKEDIN SCRAPER ----------------

def scrape_linkedin(location):

    print(f"\n========== LINKEDIN : {location.upper()} ==========\n")

    url = f"https://www.linkedin.com/jobs/search/?keywords={SEARCH_KEYWORDS}&location={location}"

    page = requests.get(url, headers=HEADERS)

    soup = BeautifulSoup(page.text, "html.parser")

    jobs = soup.find_all("a", class_="base-card__full-link")

    for job in jobs[:20]:

        title = job.text.strip()
        link = job.get("href")

        if job_matches_resume(title):
            print(title)
            print(link)
            print()


# ---------------- INDEED SCRAPER ----------------

def scrape_indeed(location):

    print(f"\n========== INDEED : {location.upper()} ==========\n")

    location_query = location.replace(" ", "+")

    url = f"https://in.indeed.com/jobs?q={SEARCH_KEYWORDS}&l={location_query}"

    page = requests.get(url, headers=HEADERS)

    soup = BeautifulSoup(page.text, "html.parser")

    jobs = soup.select("a.jcs-JobTitle")

    for job in jobs[:20]:

        title = job.text.strip()
        link = "https://in.indeed.com" + job.get("href")

        if job_matches_resume(title):
            print(title)
            print(link)
            print()


def main():

    for location in LOCATIONS:

        scrape_linkedin(location)

        scrape_indeed(location)


if __name__ == "__main__":
    main()
