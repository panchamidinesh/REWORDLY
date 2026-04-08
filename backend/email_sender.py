import os
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

SENDGRID_API_KEY = os.environ.get("api-key")
FROM_EMAIL = "panchamidinesh17work@gmail.com"  # replace with your SendGrid verified email
TEST_RECIPIENT = "panchamid.btech23@rvu.edu.in"  # replace with where you want to receive test emails

def send_email(rewritten_email, recipient_type):
    try:
        subject = f"Professional Email — via Draftly"

        message = Mail(
            from_email=FROM_EMAIL,
            to_emails=TEST_RECIPIENT,
            subject=subject,
            plain_text_content=rewritten_email
        )

        sg = SendGridAPIClient(SENDGRID_API_KEY)
        response = sg.send(message)

        if response.status_code == 202:
            return "success"
        else:
            return f"error::{response.status_code}"

    except Exception as e:
        return f"error::{str(e)}"