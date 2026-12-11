from datetime import datetime, timezone


def to_formatted_date(timestamp: int) -> str:
    return datetime.fromtimestamp(timestamp, tz=timezone.utc).strftime("%B %d, %Y")
