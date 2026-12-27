---
name: head-start
description: Start the 5-hour usage window early each morning with a tiny daily scheduled task, so it resets earlier in the day.
disable-model-invocation: true
argument-hint: "[on <reset time> | off | status]"
---

Follow `${CLAUDE_PLUGIN_ROOT}/skills/head-start/steps.md` exactly. Summary:
- `/ultimatum:head-start` or `on [time]`: ask for the reset time (default 10:30 am) and the IANA time zone if unknown. Start time = reset time minus 5 hours, keeping the exact minute. Find a task named "Head Start" with `list_triggers`. Update it with `update_trigger`, or create it once with `create_trigger`. Schedule: `CRON_TZ=<zone> <min> <hour> * * *`. Prompt: "Reply with only the single word: Ready. Use no tools."
- `off`: set it to `enabled: false`.
- `status`: show the schedule, enabled state and next run.
Never shift or jitter the minute.

Answer style: result first, few words, one next step. Never hide a warning, a failure or a skipped check.
