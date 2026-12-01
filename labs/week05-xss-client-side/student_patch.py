"""Week 5 student work: secure XSS rendering and CSRF checks."""

import html
import hmac


def render_name(value: str) -> str:
    """Return text safe to insert into an HTML text node."""
    return html.escape(value, quote=True)


def render_comment(value: str) -> str:
    """Return text safe to insert into an HTML text node."""
    return html.escape(value, quote=True)


def allow_post(session_cookie: str | None, submitted_token: str, expected_token: str) -> bool:
    """Accept a comment only for the lab session with the matching secret token."""
    if session_cookie != "abc123":
        return False

    if not submitted_token or not expected_token:
        return False

    return hmac.compare_digest(submitted_token, expected_token)
