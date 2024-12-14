import os
from email.mime.text import MIMEText
import smtplib


def send_email(message):
    # Email configuration
    username = "pratikshrestha099@gmail.com"
    password = os.getenv("PASSWORD")
    receiver = "pratikshrestha099@gmail.com"

    # Create a MIMEText email with UTF-8 encoding
    msg = MIMEText(message, "plain", "utf-8")
    msg["Subject"] = "Today's News"
    msg["From"] = username
    msg["To"] = receiver

    # Send the email using SMTP
    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()  # Start a secure connection
        server.login(username, password)
        server.sendmail(username, receiver, msg.as_string())
