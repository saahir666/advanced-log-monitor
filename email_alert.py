import smtplib
from email.mime.text import MIMEText
from config import EMAIL_ADDRESS, EMAIL_PASSWORD, ALERT_RECEIVER

def send_alert(subject, body):
    msg = MIMEText(body)
    msg["Subjecct"] = subject 
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = ALERT_RECEIVER
    
    
    try:
        with smtplib.SMTP("smtp.gmail.com", 465) as server:
            server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            server.sendmail(EMAIL_ADDRESS, ALERT_RECEIVER, msg.as_string)
            
        print("Email alert sent successfully.")
        
    except Exception as e:
        print(f"Failed to send email alert:", e)