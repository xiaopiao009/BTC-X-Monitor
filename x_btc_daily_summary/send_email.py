import smtplib
from email.mime.text import MIMEText
from config import *

def send_email(summary):
    msg = MIMEText(summary, "plain", "utf-8")
    msg["Subject"] = "BTC 每日情绪总结"
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER

    server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    server.login(EMAIL_SENDER, EMAIL_PASSWORD)
    server.send_message(msg)
    server.quit()

