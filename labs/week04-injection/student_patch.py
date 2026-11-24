"""Student task: complete the two bounded injection defenses. Sandbox only."""

import ipaddress


def authenticate(connection, username: str, password: str):
    """Return the matching (id, username) row or None."""
    cursor = connection.execute(
        "SELECT id, username FROM users WHERE username = ? AND password = ?",
        (username, password)
    )
    return cursor.fetchone()


def ping_argv(host: str) -> list[str]:
    """Return ['ping', '-c', '1', host] for a single IPv4 address."""
    try:
        address = ipaddress.IPv4Address(host)
    except (ipaddress.AddressValueError, TypeError):
        raise ValueError("Invalid IPv4 address")

    if str(address) != host:
        raise ValueError("Invalid IPv4 address")

    return ["ping", "-c", "1", str(address)]
