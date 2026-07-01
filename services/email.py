#!/usr/bin/env python
# coding: utf-8


import os
import smtplib
from email.mime.text import MIMEText
from dotenv import load_dotenv

load_dotenv()

class Email:
    def __init__(self):
        self.email_user = os.getenv("EMAIL_USER")
        self.email_pass = os.getenv("EMAIL_PASS")

    def send_email(self, to_email, subject, body):
        msg = MIMEText(body, "html")
        msg["Subject"] = subject
        msg["From"] = f"Durandhar <{self.email_user}>"
        msg["To"] = to_email

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(self.email_user, self.email_pass)
            server.send_message(msg)


