import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

# To use this in production, set these environment variables in .env
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
SMTP_USER = os.getenv("SMTP_USER", "") # your_email@gmail.com
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "") # Application password

def send_password_reset_email(to_email: str, reset_token: str):
    """
    Sends a password reset email using SMTP.
    """
    # Subject and HTML content styling
    subject = "AI Requirements Analysis - Password Reset Request"
    html_content = f"""
    <html>
      <body style="font-family: Arial, sans-serif; padding: 20px; color: #333;">
        <h2 style="color: #3354ff;">AI Requirements Change Analysis Platform</h2>
        <p>You requested a password reset. Please use the following 6-digit recovery code to reset your password:</p>
        <div style="background-color: #f4f6ff; padding: 15px; border-radius: 5px; font-size: 24px; font-weight: bold; color: #3354ff; text-align: center; width: max-content; letter-spacing: 4px; margin: 20px 0;">
            {reset_token}
        </div>
        <p>If you did not request a password reset, please ignore this email or contact support.</p>
        <br>
        <p style="font-size: 12px; color: #999;">This is an automated message. Please do not reply directly to this email.</p>
      </body>
    </html>
    """

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = f"AI Platform <{SMTP_USER}>" if SMTP_USER else "AI Platform <noreply@ai-platform.local>"
    msg["To"] = to_email

    msg.attach(MIMEText(html_content, "html"))

    if not SMTP_USER or not SMTP_PASSWORD:
        print("--------------------------------------------------")
        print(f"MOCK EMAIL SENT TO: {to_email}")
        print(f"SUBJECT: {subject}")
        print(f"TOKEN: {reset_token}")
        print("Note: To send real emails, please configure SMTP_USER and SMTP_PASSWORD in backend/.env")
        print("--------------------------------------------------")
        return True

    try:
        # Create secure connection with server and send email
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.send_message(msg)
        server.quit()
        print(f"Email successfully sent to {to_email}")
        return True
    except Exception as e:
        print(f"Failed to send email to {to_email}. Error: {str(e)}")
        raise e
