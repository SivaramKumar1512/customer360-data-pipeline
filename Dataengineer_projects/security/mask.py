# security/mask.py
def mask_email(email: str) -> str:
    if not email or '@' not in email:
        return email
    name, domain = email.split('@',1)
    return name[:3] + '***@' + domain
