import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

def send_confirmation_email(to_email, otp=None, message=None, attachment_path=None):
    from_email = 'meraevanji@gmail.com'  # Replace with your Gmail address
    password = 'sfdpdfvxwtwgmkik'  # Replace with your Gmail App Password

    # SMTP Server configuration
    smtp_server = 'smtp.gmail.com'
    smtp_port = 587  # Use 465 for SSL, or 587 for TLS

    # Create email message
    msg = MIMEMultipart()
    msg['From'] = from_email
    msg['To'] = to_email
    msg['Subject'] = 'Passport Registration Confirmation'

    body = f"Your OTP is: {otp}" if otp else message
    msg.attach(MIMEText(body, 'plain'))

    # If there's an attachment (PDF), attach it
    if attachment_path:
        with open(attachment_path, 'rb') as f:
            attachment = MIMEText(f.read())
            attachment.add_header('Content-Disposition', 'attachment', filename=attachment_path)
            msg.attach(attachment)

    try:
        # Establish connection to the SMTP server
        server = smtplib.SMTP(smtp_server, smtp_port)
        server.starttls()  # Start TLS encryption
        server.login(from_email, password)
        text = msg.as_string()
        server.sendmail(from_email, to_email, text)
        server.quit()  # Close the server connection

        print(f"Email sent successfully to {to_email}")

    except Exception as e:
        print(f"Error sending email: {e}")
