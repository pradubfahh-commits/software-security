
"""Student task: authenticate tokens and authorize each object. Sandbox only."""

import jwt


def decode_identity(token: str, secret: str, audience: str) -> str:
    """Return the authenticated subject or raise jwt.InvalidTokenError."""

    payload = jwt.decode(
        token,
        secret,
        algorithms=["HS256"],
        audience=audience,
        options={
            "require": ["sub", "exp", "aud"]
        }
    )

    user = payload.get("sub")

    if not isinstance(user, str) or not user.strip():
        raise jwt.InvalidTokenError("Invalid subject")

    return user


def owns_order(user: str, order: dict) -> bool:
    """Return True only when the authenticated user owns this order."""

    return user == order.get("owner")
