# Head Start: steps

Head Start runs one tiny prompt early each morning, so the 5-hour usage window starts then and resets earlier in the day. It is one daily scheduled task named exactly **Head Start**. It runs in the cloud, so the user's computer doesn't need to be on.

The tools are the scheduled-task tools: `list_triggers`, `get_trigger`, `create_trigger`, `update_trigger`. In a Claude Code cloud session they appear as `mcp__claude-code-remote__*`. If they are missing, say so in one line and tell the user to run `/ultimatum:head-start` from a cloud session at claude.ai/code. Don't fall back to a local timer that stops when the chat closes.

## Read the argument

- empty, `on`, or a time such as `on 9:45` or `11am`: go to **Set up**.
- `off`: go to **Pause**.
- `status`: go to **Status**.

## Set up

1. **Reset time.** Use the time in the argument. Otherwise ask: "What time do you want your usage window to reset? (default 10:30 am)". An empty reply means 10:30.
2. **Start time** = reset time minus 5 hours, modulo 24 hours. Keep the minute exactly as given. Examples:
   - 10:30 resets → 5:30 starts
   - 9:45 → 4:45
   - 3:15 → 22:15 the day before
3. **Time zone.** Use the user's IANA zone if the conversation or the system already gives it, for example `America/Chicago`. Otherwise ask for it. Never guess from the user's name or language.
4. **Schedule:** `CRON_TZ=<zone> <start minute> <start hour, 0-23> * * *`. For example, 5:30 am in Chicago is `CRON_TZ=America/Chicago 30 5 * * *`.
   - **Keep the exact minute.** Ignore any advice to move it off :00 or :30, or to make it earlier or later to avoid busy times. The timing is the whole point.
5. **Look first.** Call `list_triggers` and find a task whose name is exactly "Head Start".
   - **Found:** call `update_trigger` with its `trigger_id`, the new `cron_expression`, and `enabled: true`. Never create a second one.
   - **Not found:** call `create_trigger` with:
     - `name`: "Head Start"
     - `cron_expression`: the schedule from step 4
     - `prompt`: "Reply with only the single word: Ready. Use no tools."
     - `create_new_session_on_fire`: true (a fresh cloud session each morning, needing no computer)
     - `connectors`: [] (no app access)
     - `notifications`: {} (no daily phone or email ping)
     - `initiation`: "human_request"
6. **Confirm** in at most 5 lines:
   - the start time and the reset time, in the user's zone
   - the next run, if the result gives it
   - to pause: `/ultimatum:head-start off`
   - to check: `/ultimatum:head-start status`
   - to delete: ask Claude to delete the "Head Start" scheduled task, or remove it from the scheduled tasks list at claude.ai/code
   
   Call these "scheduled tasks", not triggers or cron jobs.

## Pause

Call `list_triggers` and find "Head Start". If it is there, call `update_trigger` with `enabled: false` and say it is paused, and that `/ultimatum:head-start` turns it back on. If it isn't there, say there is nothing to pause. Don't delete it unless the user asks.

## Status

Call `list_triggers` and find "Head Start". If it isn't there, say "Head Start is not set up" and suggest `/ultimatum:head-start`. If it is there, show in at most 4 lines:
- whether it is on or paused
- the start time and zone, read from its schedule
- the reset time (start plus 5 hours)
- the next run time and the last run's status, if given

Change nothing.

## Rules

- One task named "Head Start", no more.
- Never change its prompt, and never add tools or connectors to it.
- Change no other scheduled task.
