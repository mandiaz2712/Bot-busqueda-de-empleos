# mailer.py
import smtplib
from email.message import EmailMessage
from config import EMAIL, EMAIL_PASSWORD, CV_PATH

def send_cv(to_email, company, position):
    msg = EmailMessage()
    msg["Subject"] = f"Postulación {position} – Ingeniería Informática"
    msg["From"] = EMAIL
    msg["To"] = to_email

    msg.set_content(f"""
Estimado/a,

Junto con saludar, adjunto mi CV para postular al cargo de {position} en {company}.

Soy Ingeniero en Informática con interés en ciberseguridad, motivado por aprender y aportar desde el primer día.

Quedo atento a cualquier información adicional.
Saludos cordiales.
    """)

    with open(CV_PATH, "rb") as f:
        msg.add_attachment(
            f.read(),
            maintype="application",
            subtype="pdf",
            filename="CV_Manuel_Diaz.pdf"
        )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(EMAIL, EMAIL_PASSWORD)
        smtp.send_message(msg)