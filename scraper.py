# scraper.py
import requests

def get_jobs():
    url = "https://remotive.com/api/remote-jobs"

    response = requests.get(url, timeout=10)
    data = response.json()

    jobs = []

    for job in data["jobs"]:
        jobs.append({
            "title": job["title"],
            "company": job["company_name"],
            "link": job["url"]
        })

    return jobs
