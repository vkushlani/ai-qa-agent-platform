from app_datetime_manager import (
    get_current_date,
    get_current_time,
    get_relative_date,
    get_datetime_context
)

print("Today's Date:", get_current_date())

print("Current Time:", get_current_time())

print("Yesterday:", get_relative_date(-1))

print("Tomorrow:", get_relative_date(1))

print("India Time:", get_current_time("Asia/Kolkata"))

print("New York Time:", get_current_time("America/New_York"))

print("London Time:", get_current_time("Europe/London"))

print("\nAI Runtime Context:")

print(get_datetime_context())

from app_datetime_manager import handle_datetime_question

questions = [
    "What is today's date?",
    "What day is it today?",
    "What was yesterday's date?",
    "What is tomorrow's date?",
    "What is the current year?",
    "What is the current time?",
    "What time is it in India?",
    "What time is it in London?",
    "What is the latest Selenium version today?",
    "Generate test cases for login functionality."
]

print("\nDIRECT QUESTION TESTING")

for question in questions:

    print("\nQuestion:", question)

    print("Answer:", handle_datetime_question(question))