from email.message import EmailMessage
import smtplib
from logger import log_error
import config


msg = EmailMessage()
def send_report():
    with open("report.txt","r",encoding="utf-8") as file:
        repo=file.read()
    with open("employees.csv","rb")as file2:
        data=file2.read()
         

    msg["Subject"]="Employe Monthly Report"
    msg["From"]=config.EMAIL
    msg["To"]=config.receiver
    msg.set_content(repo)
    msg.add_attachment(
        data,
        maintype="application",
        subtype="octet-stream",
        filename="employees.csv"
    )
    try:
        server=smtplib.SMTP(config.SMTP_SERVER,config.SMTP_PORT)
        server.starttls()
        server.login(config.EMAIL,config.PASSWORD)
        server.send_message(msg)
        print("report sent succesfully")
    except Exception as e:
        log_error(f"Email sending failed: {e}")
