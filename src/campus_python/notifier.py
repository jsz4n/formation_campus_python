import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def send_report_email(report_text: str, config) -> bool:
    """Send monthly report via SMTP to configured recipients.

    Args:
        report_text: The text content of the report to send.
        config: Config object containing SMTP configuration and recipients.

    Returns:
        True if all emails sent successfully, False otherwise.
    """
    if not config.REPORT_RECIPIENTS:
        print("  Aucun destinataire configuré dans REPORT_RECIPIENTS")
        return False

    print("Envoi du rapport par email...")
    try:
        # Create SMTP connection
        server = smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT, timeout=10)
        server.starttls()
        server.login(config.SMTP_USER, config.SMTP_PASSWORD)

        for recipient in config.REPORT_RECIPIENTS:
            msg = MIMEMultipart()
            msg["From"] = config.SMTP_USER
            msg["To"] = recipient
            msg["Subject"] = "Rapport Mensuel Clients"
            msg.attach(MIMEText(report_text, "plain", "utf-8"))

            server.send_message(msg)

        server.quit()
        print("  Rapport envoyé")
        return True
    except Exception as e:
        print(f"  Erreur envoi email : {e}")
        return False
