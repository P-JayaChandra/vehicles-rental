"""Security helpers for session and redirect handling."""
from urllib.parse import urlparse

def safe_local_redirect(target):
    if not target: return None
    parsed=urlparse(target)
    if parsed.scheme or parsed.netloc or not target.startswith("/") or target.startswith("//"): return None
    return target

def password_policy(password):
    errors=[]
    if len(password or "") < 8: errors.append("Use at least 8 characters")
    if not any(c.isupper() for c in (password or "")): errors.append("Add an uppercase letter")
    if not any(c.islower() for c in (password or "")): errors.append("Add a lowercase letter")
    if not any(c.isdigit() for c in (password or "")): errors.append("Add a number")
    return errors
