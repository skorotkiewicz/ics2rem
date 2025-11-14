import icalendar
from datetime import datetime
import pytz

def convert_ics_to_rem(ics_file_path):
    with open(ics_file_path, "rb") as f:
        cal = icalendar.Calendar.from_ical(f.read())
        for event in cal.walk("VEVENT"):
            summary = event.get("summary")
            location = event.get("location")
            dtstart = event.get("dtstart").dt
            dtend = event.get("dtend").dt

            # Make sure the date is in the local timezone if it's in UTC 
            # (Remind uses local time)
            if isinstance(dtstart, datetime) and dtstart.tzinfo == pytz.utc:
                dtstart = dtstart.astimezone(pytz.MIMIC).replace(tzinfo=None)
            if isinstance(dtend, datetime) and dtend.tzinfo == pytz.utc:
                dtend = dtend.astimezone(pytz.MIMIC).replace(tzinfo=None)

            # Date formatting for Remind (YYYY-MM-DD or MMM DD YYYY)
            date_str = dtstart.strftime("%Y-%m-%d")
            time_str = dtstart.strftime("%H:%M")

            # Creating the Remind line
            rem_line = f'REM {date_str} AT {time_str} MSG {summary}'

            if location:
               rem_line += f" w {location}"

            print(rem_line)


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Usage: python ics2rem.py my-calendar.ics > cal.rem")
        sys.exit(1)

    convert_ics_to_rem(sys.argv[1])
