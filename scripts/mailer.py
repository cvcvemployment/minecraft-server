import smtplib
import os
from email.mime.text import MIMEText
from dotenv import dotenv_values

config = dotenv_values("/home/pc2/minecraft-server/.env")

def send_email(subject, body):
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = config["GMAIL_USER"]
    msg["To"] = config["ALERT_TO"]

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(config["GMAIL_USER"], config["GMAIL_APP_PASSWORD"])
        server.send_message(msg)

if __name__ == "__main__":
    send_email("Test", "Mailer works!")
