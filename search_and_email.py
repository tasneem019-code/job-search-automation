import os
import smtplib
import requests
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

SERPAPI_KEY = os.getenv("SERPAPI_KEY")
EMAIL_TO = os.getenv("EMAIL_TO")
EMAIL_FROM = os.getenv("EMAIL_FROM")
SMTP_HOST = os.getenv("SMTP_HOST")
SMTP_PORT = int(os.getenv("SMTP_PORT"))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASS = os.getenv("SMTP_PASS")

QUERY = "entry-level web designer jobs AI startups"
URL = "https://serpapi.com/search.json"

params = {
    "q": QUERY,
    "engine": "google",
    "api_key": SERPAPI_KEY,
    "num": 10,
}

response = requests.get(URL, params=params)
data = response.json()

results = []
for r in data.get("organic_results", [])[:10]:
    results.append(f"🔗 {r.get('title')}\n{r.get('link')}\n{r.get('snippet','')}\n")

html = "<h2>Daily Job Results</h2>"
for r in results:
    html += "<p>" + r.replace("\n", "<br>") + "</p>"

msg = MIMEMultipart("alternative")
msg["Subject"] = f"Daily Web Designer Jobs - {datetime.now().date()}"
msg["From"] = EMAIL_FROM
msg["To"] = EMAIL_TO

msg.attach(MIMEText(html, "html"))

with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
    server.starttls()
    server.login(SMTP_USER, SMTP_PASS)
    server.sendmail(EMAIL_FROM, EMAIL_TO, msg.as_string())

print("✅ Email sent!")
