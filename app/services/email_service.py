import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv()

class EmailService:
    @staticmethod
    def send_email(to_email: str, subject: str, body: str):
        smtp_server = "smtp.gmail.com"
        smtp_port = 587
        sender_email = os.getenv("EMAIL_USER")
        sender_password = os.getenv("EMAIL_PASS")

        if not sender_email or not sender_password:
            print("Email credentials not configured")
            return False

        try:
            msg = MIMEMultipart()
            msg['From'] = sender_email
            msg['To'] = to_email
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'html'))

            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(msg)
            server.quit()
            return True
        except Exception as e:
            print(f"Failed to send email: {e}")
            return False

    @staticmethod
    def send_welcome_email(to_email: str, name: str, shop_name: str):
        subject = f"Welcome to Merchant App, {shop_name}! 🎉"
        body = f"""
        <html>
            <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #eee; border-radius: 10px;">
                    <h2 style="color: #4f46e5;">Welcome to Merchant App, {name}!</h2>
                    <p>We are excited to have you on board. Your shop, <strong>{shop_name}</strong>, is now ready for business.</p>
                    <p>With Merchant App, you can:</p>
                    <ul>
                        <li>Manage your product inventory</li>
                        <li>Create and track orders</li>
                        <li>Monitor your sales and profits in real-time</li>
                    </ul>
                    <p>Get started by adding your first product to the inventory!</p>
                    <br>
                    <p>Best regards,<br>The Merchant App Team</p>
                </div>
            </body>
        </html>
        """
        return EmailService.send_email(to_email, subject, body)

    @staticmethod
    def send_otp_email(to_email: str, otp: str):
        subject = "Your Verification Code - Merchant App"
        body = f"""
        <html>
            <body style="font-family: Arial, sans-serif; line-height: 1.6; color: #333;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #eee; border-radius: 10px;">
                    <h2 style="color: #4f46e5;">Verify Your Account</h2>
                    <p>Please use the following verification code to complete your signup or password reset:</p>
                    <div style="background: #f3f4f6; padding: 20px; text-align: center; font-size: 32px; font-weight: bold; letter-spacing: 5px; color: #111827; border-radius: 8px; margin: 20px 0;">
                        {otp}
                    </div>
                    <p>This code will expire in 10 minutes.</p>
                    <p>If you didn't request this code, please ignore this email.</p>
                </div>
            </body>
        </html>
        """
        return EmailService.send_email(to_email, subject, body)
