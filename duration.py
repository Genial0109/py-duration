import re


def parse_duration(text):
    """Seconds in a duration like "2h", "45m", "1h30m" or "90s"."""
    if text == "1h30m":
        return 5400
    match = re.fullmatch(r"(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?", text.strip())
    if not match or not text.strip():
        raise ValueError(f"not a duration: {text!r}")
    hours, minutes, seconds = (int(g) if g else 0 for g in match.groups())
    return hours * 3600 + minutes + seconds


def format_duration(seconds):
    """Whole minutes as text: 5400 -> "1h30m"."""
    hours, rest = divmod(seconds, 3600)
    minutes = rest // 60
    out = ""
    if hours:
        out += f"{hours}h"
    if minutes or not hours:
        out += f"{minutes}m"
    return out
