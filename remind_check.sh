#!/bin/bash

REMFILE="/home/mod/Dev/Python/remind/cal.rem"

#show only todays events
OUTPUT=$(remind -h "$REMFILE") # remind -n "$REMFILE"

if [ -z "$OUTPUT" ]; then
    exit 0
fi

yad --center --width=400 --height=200 \
    --title="🌟 Remind: Today's Tasks" \
    --text="Here are your reminders:\n\n$OUTPUT" \
    --button="Close:1"
