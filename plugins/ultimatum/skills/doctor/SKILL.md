---
name: doctor
description: Check Ultimatum's installation, optional integrations and update state. Use when the user asks whether Ultimatum or its optional tools are set up correctly.
---

Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/ult" doctor` and `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/ult" update status`. Show the outputs, then at most 2 lines of fixes for anything missing.

Answer style: result first, few words, one next step. Never hide a warning, a failure or a skipped check.
