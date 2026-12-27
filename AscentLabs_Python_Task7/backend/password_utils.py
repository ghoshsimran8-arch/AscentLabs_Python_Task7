"""Core password analysis and secure password generation utilities.

This module never stores passwords. Callers should avoid logging password inputs.
"""
from __future__ import annotations

import secrets
import string
from typing import Iterable

CONFUSING_CHARACTERS = set("0O1lI|")


def _character_groups(exclude_confusing: bool = False) -> dict[str, str]:
    groups = {
        "uppercase": string.ascii_uppercase,
        "lowercase": string.ascii_lowercase,
        "numbers": string.digits,
        "symbols": "!@#$%^&*()-_=+[]{};:,.?/~",
    }
    if exclude_confusing:
        groups = {
            name: "".join(ch for ch in chars if ch not in CONFUSING_CHARACTERS)
            for name, chars in groups.items()
        }
    return groups


def check_password_strength(password: str) -> dict:
    """Return a transparent educational strength score and criterion breakdown."""
    if not isinstance(password, str):
        password = ""

    length = len(password)
    checks = {
        "length": length >= 12,
        "uppercase": any(ch.isupper() for ch in password),
        "lowercase": any(ch.islower() for ch in password),
        "numbers": any(ch.isdigit() for ch in password),
        "symbols": any(not ch.isalnum() and not ch.isspace() for ch in password),
    }

    # Length contributes up to 30 points; each character class contributes points.
    if length >= 16:
        length_points = 30
    elif length >= 12:
        length_points = 25
    elif length >= 8:
        length_points = 15
    else:
        length_points = min(10, length * 2)

    score = (
        length_points
        + (15 if checks["uppercase"] else 0)
        + (15 if checks["lowercase"] else 0)
        + (20 if checks["numbers"] else 0)
        + (20 if checks["symbols"] else 0)
    )
    score = min(100, score)

    if score < 30:
        rating = "Very Weak"
        advice = "Use a longer password and add more character types."
    elif score < 50:
        rating = "Weak"
        advice = "Add length, numbers, and special characters."
    elif score < 70:
        rating = "Moderate"
        advice = "Try 16 or more characters and include varied character types."
    elif score < 85:
        rating = "Strong"
        advice = "Good work. A longer, unique passphrase can improve it further."
    else:
        rating = "Very Strong"
        advice = "Looks strong by these basic checks. Use it only for one account."

    return {
        "score": score,
        "rating": rating,
        "checks": checks,
        "length": length,
        "advice": advice,
    }


def generate_password(
    length: int = 16,
    use_uppercase: bool = True,
    use_lowercase: bool = True,
    use_numbers: bool = True,
    use_symbols: bool = True,
    exclude_confusing: bool = False,
) -> str:
    """Generate a cryptographically secure password with each selected type present."""
    if not isinstance(length, int) or isinstance(length, bool):
        raise ValueError("Password length must be a whole number.")
    if not 4 <= length <= 128:
        raise ValueError("Choose a password length between 4 and 128 characters.")

    selected = {
        "uppercase": use_uppercase,
        "lowercase": use_lowercase,
        "numbers": use_numbers,
        "symbols": use_symbols,
    }
    groups = _character_groups(exclude_confusing)
    active_groups = [groups[name] for name, enabled in selected.items() if enabled]

    if not active_groups:
        raise ValueError("Select at least one character type.")
    if length < len(active_groups):
        raise ValueError("Password length must be at least the number of selected character types.")
    if any(not group for group in active_groups):
        raise ValueError("One of the selected character groups is empty.")

    # Guarantee at least one character from every selected group.
    password_chars = [secrets.choice(group) for group in active_groups]
    pool = "".join(active_groups)
    password_chars.extend(secrets.choice(pool) for _ in range(length - len(password_chars)))

    # Use a cryptographically secure shuffle rather than random.shuffle.
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)
