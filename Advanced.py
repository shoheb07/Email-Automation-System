import smtplib

emails = [
    "user1@gmail.com",
    "user2@gmail.com",
    "user3@gmail.com"
]

sender_email = "your_email@gmail.com"
password = "your_app_password"

server = smtplib.SMTP("smtp.gmail.com", 587)

server.starttls()

server.login(sender_email, password)

for email in emails:

    subject = "Bulk Email"
    message = "Hello from Python Automation."

    full_message = f"Subject:{subject}\n\n{message}"

    server.sendmail(
        sender_email,
        email,
        full_message
    )

print("Bulk Emails Sent Successfully!")

server.quit()
