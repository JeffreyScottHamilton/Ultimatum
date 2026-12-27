# Desktop programs on Windows

Read when testing a Windows desktop app, opening a terminal for the user, or studying an old program the user owns.

## Test a desktop app

- Use UI Automation (pywinauto, FlaUI or the repo's tool). Give controls stable automation ids; fix the app if they are missing.
- Start each test with a fresh process and its own data folder. Wait for a state, never for a fixed time. Close every process in teardown, and only those the test started.
- Screen coordinates and image matching are the last choice: scaling and themes break them.
- Canvas or game areas need a hook that reports state.
- Keep a screenshot and the control tree on failure. CI needs a real desktop session.
- Test at 100% and 150% scaling, by keyboard alone, and with long and non-English paths.

## Open a terminal for the user

Prefer the app's own terminal tool. Otherwise show the exact command first, pass arguments as a list, open in the project folder, and say what will run. Never start an elevated window without a yes.

## Understand an old program

Only software the user owns or may study. Record behaviour before reading code: inputs, outputs, files, registry, network. Note each finding as seen, inferred or unknown. Work in a disposable machine for unknown files. The result is a behaviour description and tests for a new version, not a way around licensing or protection.
