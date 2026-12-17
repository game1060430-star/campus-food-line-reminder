#!/usr/bin/env python3
"""Generate a Render-compatible PBKDF2 hash for the hygiene owner PIN."""

import getpass
import hashlib
import secrets


ITERATIONS = 500_000


def main() -> None:
    password = getpass.getpass("New owner PIN: ")
    confirmation = getpass.getpass("Confirm owner PIN: ")
    if not password or password != confirmation:
        raise SystemExit("PINs are empty or do not match; no hash was generated.")
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)
    print(f"{ITERATIONS}:{salt.hex()}:{digest.hex()}")


if __name__ == "__main__":
    main()
