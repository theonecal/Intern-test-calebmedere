"""Deterministic access-deadline calculations."""

from datetime import date, timedelta

ACCESS_WEEKS = 12
EXTENSION_WEEKS = 4
WARN_DAYS = 14


def access_end_date(enrolled, extension_used=False):
    weeks = ACCESS_WEEKS + (EXTENSION_WEEKS if extension_used else 0)
    return enrolled + timedelta(weeks=weeks)


def access_status(enrolled, today=None, extension_used=False):
    today = today or date.today()
    if enrolled > today:
        raise ValueError("The enrolment date is in the future.")

    end = access_end_date(enrolled, extension_used)
    days_left = (end - today).days

    if days_left < 0:
        level = "ended"
        message = (
            f"Your access ended on {end:%d %b %Y}. "
            "Extensions cannot be granted after access has ended (§5)."
        )
    elif days_left <= WARN_DAYS:
        level = "soon"
        if extension_used:
            advice = "You have already used your one extension (§5)."
        else:
            advice = (
                "You can request one 4-week extension through the Help button "
                "on the course page, before your access ends (§5)."
            )
        message = (
            f"Heads up: your access ends on {end:%d %b %Y}, "
            f"in {days_left} day(s). {advice}"
        )
    else:
        level = "ok"
        message = (
            f"You have {days_left} days of access left, "
            f"until {end:%d %b %Y} (§5)."
        )

    return {
        "level": level,
        "days_left": days_left,
        "end_date": end,
        "message": message,
    }
