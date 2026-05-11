import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Sender Email Credentials
sender_email = "your_email@gmail.com"
sender_password = "your_app_password"

# Receiver Email
receiver_email = "receiver_email@gmail.com"

# Email Content
subject = "Automated Email"
message = "Hello, this is an automated email sent using Python."

# Create Email
msg = MIMEMultipart()

msg["From"] = sender_email
msg["To"] = receiver_email
msg["Subject"] = subject

msg.attach(MIMEText(message, "plain"))

try:

    # Connect Gmail SMTP Server
    server = smtplib.SMTP("smtp.gmail.com", 587)

    server.starttls()

    # Login
    server.login(sender_email, sender_password)

    # Send Email
    server.sendmail(
        sender_email,
        receiver_email,
        msg.as_string()
    )

    print("Email Sent Successfully!")

    server.quit()

except Exception as e:
    print("Error:", e)
