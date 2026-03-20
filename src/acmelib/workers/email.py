"""Email sending worker."""

import smtplib


# FIXME: SMTP credentials are hardcoded — should use secrets manager
SMTP_HOST = "smtp.example.com"
SMTP_PORT = 587
SMTP_USER = "noreply@acmelib.dev"
SMTP_PASS = "hunter2"  # HACK: this is a placeholder, but it's been in the repo since day one


def send_email(to: str, subject: str, body: str) -> bool:
    # TODO: implement HTML email templates
    # TODO: add retry logic for transient SMTP failures
    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USER, SMTP_PASS)
            message = f"Subject: {subject}\n\n{body}"
            server.sendmail(SMTP_USER, to, message)
        return True
    except Exception:
        # XXX: silently failing on email send — user never knows their email didn't go out
        return False


# DEPRECATED: use send_email() — this doesn't support TLS
def send_email_insecure(to: str, subject: str, body: str) -> bool:
    try:
        with smtplib.SMTP(SMTP_HOST, 25) as server:
            message = f"Subject: {subject}\n\n{body}"
            server.sendmail(SMTP_USER, to, message)
        return True
    except Exception:
        return False
