from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import re


# Default application timezone
DEFAULT_TIMEZONE = "America/Chicago"


# ======================================
# CURRENT DATE AND TIME
# ======================================

def get_current_datetime(timezone=DEFAULT_TIMEZONE):

    return datetime.now(ZoneInfo(timezone))


def get_current_date(timezone=DEFAULT_TIMEZONE):

    current = get_current_datetime(timezone)

    return current.strftime("%A, %B %d, %Y")


def get_current_time(timezone=DEFAULT_TIMEZONE):

    current = get_current_datetime(timezone)

    return current.strftime("%I:%M:%S %p %Z")


# ======================================
# RELATIVE DATES
# ======================================

def get_relative_date(days, timezone=DEFAULT_TIMEZONE):

    current = get_current_datetime(timezone)

    target_date = current + timedelta(days=days)

    return target_date.strftime("%A, %B %d, %Y")


# ======================================
# RUNTIME CONTEXT FOR AI AGENTS
# ======================================

def get_datetime_context(timezone=DEFAULT_TIMEZONE):

    current = get_current_datetime(timezone)

    return f"""
Current Date: {current.strftime("%A, %B %d, %Y")}
Current Time: {current.strftime("%I:%M:%S %p %Z")}
Current Year: {current.year}
Timezone: {timezone}

Use this runtime information as the authoritative
source for the current date and time.

Do not use historical conversation dates or
training data to determine today's date.
"""

# ======================================
# HANDLE DIRECT DATE AND TIME QUESTIONS
# ======================================

def handle_datetime_question(question):

    query = question.lower().strip()
    query = re.sub(r"[?.!]+$", "", query).strip()
    query = query.replace("’", "'")

    if query in [
        "what is today's date",
        "what is the date today",
        "what is today’s date",
        "what is the current date",
        "what's today's date",
        "today's date",
        "current date",
        "what is the date"
    ]:

        return f"Today is {get_current_date()} (Central Time)."
    elif query in [
        "what day is it today",
        "what day is today",
        "what day is it",
        "what day of the week is it",
        "what is today's day",
        "what day is it now"
    ]:

        day = get_current_datetime().strftime("%A")

        return f"Today is {day}."
    
    elif query in [
        "what was yesterday's date",
        "what was the date yesterday",
        "what day was yesterday",
        "yesterday's date"
    ]:

        return f"Yesterday was {get_relative_date(-1)}."

    elif query in [
        "what is tomorrow's date",
        "what is the date tomorrow",
        "what day is tomorrow",
        "tomorrow's date"
    ]:

        return f"Tomorrow is {get_relative_date(1)}."

    elif query in [
        "what is the current year",
        "what year is it",
        "what year is it now",
        "current year"
    ]:

        return f"The current year is {get_current_datetime().year}."

    elif query in [
        "what time is it",
        "what is the current time",
        "current time",
        "what time is it now"
    ]:

        return f"The current time is {get_current_time()}."

    elif re.fullmatch(
        r"(what time is it|what is the current time|current time) in (.+)",
        query
    ):

        location = query.split(" in ", 1)[1]

        timezone_mapping = {
            "india": "Asia/Kolkata",
            "dallas": "America/Chicago",
            "texas": "America/Chicago",
            "chicago": "America/Chicago",
            "new york": "America/New_York",
            "california": "America/Los_Angeles",
            "los angeles": "America/Los_Angeles",
            "london": "Europe/London",
            "dubai": "Asia/Dubai",
            "singapore": "Asia/Singapore",
            "tokyo": "Asia/Tokyo"
        }

        if location in timezone_mapping:

            timezone = timezone_mapping[location]

            return (
                f"The current time in {location.title()} is "
                f"{get_current_time(timezone)}."
            )

    return None