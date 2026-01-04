import requests
from bs4 import BeautifulSoup

URL = "https://www.getonbrd.com/jobs?country=Chile&query=junior"

def get_jobs():
    response = requests.get(URL, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")

    jobs = []

    for job in soup.select("a.gb-results-list__item"):
        title = job.select_one("strong")
        company = job.select_one("span")

        if title:
            jobs.append({
                "title": title.text.strip(),
                "company": company.text.strip() if company else "N/A",
                "source": "GetOnBoard"
            })

    return jobs
