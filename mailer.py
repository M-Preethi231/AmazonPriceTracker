import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os


def send_price_alert(to_email, title, url, current_price, threshold):
    sender = os.getenv("MAIL_USER")
    password = os.getenv("MAIL_PASS")

    if not sender or not password:
        print("❌ ERROR: MAIL_USER or MAIL_PASS not set in .env")
        return

    msg = MIMEMultipart()
    msg["From"] = sender
    msg["To"] = to_email
    msg["Subject"] = f"📢 Price Drop Alert: {title[:60]}"

    body = f"""
    <html>
        <body>
            <h2>📉 Amazon Price Alert</h2>
            <p><strong>{title}</strong></p>
            <p>✅ Current Price: ₹{current_price}</p>
            <p>🎯 Your Threshold: ₹{threshold}</p>
            <p><a href="{url}">👉 View Product</a></p>
        </body>
    </html>
    """

    msg.attach(MIMEText(body, "html"))

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender, password)
            server.send_message(msg)
        print(f"✅ Email sent to {to_email}")
    except Exception as e:
        print(f"❌ Failed to send email: {e}")
