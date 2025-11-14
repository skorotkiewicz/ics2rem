# ics2rem + reminder

A minimal toolset for converting ICS calendar files to Remind format and displaying daily reminders via desktop notifications.

## Overview

This project provides a simple workflow for importing calendar events from ICS files into Remind, a powerful calendar and reminder system. It includes a notification script that displays reminders using `yad` for a clean desktop experience.

## Components

- **`ics2rem.py`** — Converts ICS calendar files to Remind format
- **`remind_check.sh`** — Checks and displays reminders via desktop notifications
- **`cal.rem`** — Remind calendar file (generated from ICS)

## Usage

### Convert ICS to Remind

```bash
python ics2rem.py your-calendar.ics > cal.rem
mkdir ~/.reminders && mv cal.rem ~/.reminders 
```

### Check Reminders

```bash
./remind_check.sh
```

## Setup

### Dependencies

- Python 3 with `icalendar` and `pytz`
- `remind` (calendar/reminder system)
- `yad` (dialog utility)

### Automated Reminders

To run reminders automatically via cron:

1. Install cronie:
   ```bash
   sudo pacman -S cronie
   sudo systemctl enable cronie.service
   sudo systemctl start cronie.service
   ```

2. Add to crontab (`crontab -e`):
   ```sh
   0 0,3 * * * DISPLAY=:0 XAUTHORITY=$(find /tmp -maxdepth 1 -name "xauth_*" | head -n 1) /home/$USER/remind/remind_check.sh 2>&1
   ```

This runs reminders at midnight and 3 AM daily.
