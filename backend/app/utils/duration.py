"""Duration parsing utility for flexible input like '25m', '1.5h', '2h30m'."""

import re
from datetime import timedelta


def parse_duration(input_str: str) -> float | None:
    """
    Parse a duration string into seconds.

    Supported formats:
    - "25m" -> 1500 seconds (25 minutes)
    - "1.5h" -> 5400 seconds (1.5 hours)
    - "90min" -> 5400 seconds (90 minutes)
    - "2h30m" -> 9000 seconds (2 hours 30 minutes)
    - "45s" -> 45 seconds
    - "1h15m30s" -> 4530 seconds (1 hour 15 minutes 30 seconds)

    Args:
        input_str: Duration string to parse.

    Returns:
        Duration in seconds, or None if invalid.
    """
    if not input_str or not isinstance(input_str, str):
        return None

    input_str = input_str.strip().lower()

    if not input_str:
        return None

    # Try to match patterns like "1h30m" or "25m" or "1.5h"
    pattern = r"(?:(\d+(?:\.\d+)?)\s*h)?\s*(?:(\d+(?:\.\d+)?)\s*m(?:in)?)?\s*(?:(\d+(?:\.\d+)?)\s*s)?"
    match = re.fullmatch(pattern, input_str)

    if not match:
        return None

    hours_str, minutes_str, seconds_str = match.groups()

    # Check if at least one component was parsed
    if hours_str is None and minutes_str is None and seconds_str is None:
        return None

    try:
        hours = float(hours_str) if hours_str else 0
        minutes = float(minutes_str) if minutes_str else 0
        seconds = float(seconds_str) if seconds_str else 0

        total_seconds = hours * 3600 + minutes * 60 + seconds

        if total_seconds <= 0:
            return None

        return total_seconds
    except (ValueError, TypeError):
        return None


def seconds_to_timedelta(seconds: float) -> timedelta:
    """
    Convert seconds to timedelta.

    Args:
        seconds: Duration in seconds.

    Returns:
        timedelta object.
    """
    return timedelta(seconds=seconds)


def format_duration(seconds: float) -> str:
    """
    Format duration in seconds to human-readable string.

    Args:
        seconds: Duration in seconds.

    Returns:
        Formatted string like "1h 23m 45s" or "23m 45s".
    """
    if seconds < 0:
        return "0s"

    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)

    parts = []
    if hours > 0:
        parts.append(f"{hours}h")
    if minutes > 0:
        parts.append(f"{minutes}m")
    if secs > 0 or not parts:
        parts.append(f"{secs}s")

    return " ".join(parts)
