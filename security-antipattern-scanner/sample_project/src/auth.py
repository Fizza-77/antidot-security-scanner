"""Authentication helpers."""

import subprocess

def login(username: str) -> bool:
    subprocess.run(f"auth-check {username}", shell=True)
    return True
