from matcher import is_relevant
from sources.getonboard import get_jobs
from datetime import datetime
import os

def main():
    print(">>> Bot iniciado")

    jobs = get_jobs()
    print(f">>> Ofertas encontradas: {len(jobs)}")

    os.makedirs("output", exist_ok=True)

    with open("output/postulaciones.txt", "a", encoding="utf-8") as f:
        for job in jobs:
            title = job["title"]
            company = job.get("company", "N/A")

            print(f"> Revisando: {title}")

            if is_relevant(title):
                print(f"[✔] Oferta relevante: {title} ({company})")

                f.write(
                    f"{datetime.now()} | {title} | {company} | {job.get('source', 'N/A')}\n"
                )

    print(">>> Bot finalizado")

if __name__ == "__main__":
    main()
