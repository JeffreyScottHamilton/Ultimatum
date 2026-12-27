# Existing and inherited code

Read when working in an old or unfamiliar codebase, changing a shared module, or bringing docs back in line. Finding your way: `../discovery.md`. Structure: `../architecture.md`.

## Fit in first

- Read three close neighbours of the file. Copy their naming, errors, layout and tests, even if you would choose otherwise. No drive-by modernizing.
- Characterize before changing: tests that record what the code does now, odd parts included. Ask whether an oddity is relied on before fixing it.

## What will this change touch?

1. List the outside behaviour that changes: signature, data, timing, errors, events, config.
2. Find callers with `ult refs` and `ult map`, then text search for dynamic use: strings, templates, reflection, SQL, other repos.
3. Sort: must change, must test, only tell. Give evidence per line, and say what search cannot see.
4. After the change compare again with the real diff.

## Module rules

For a repo with several dependent modules, keep a short table: module, owner, public surface, who depends on it (from a tool, not from memory), and the command that proves it works. When one changes, run its command and those of its dependents. Skip this for small repos.

## Remove code safely

Prove it is unused (tool plus text search plus dynamic use), remove one group at a time, test, commit. Anything public or loaded by name needs the user's yes.

## Specs from code

Write what the system does as short rules with `file:line` and the test that proves each. Mark intended, accidental or unknown. Do not turn a bug into a requirement.

## Docs that stay true

- One home per fact; link instead of copying. Generate what can be generated.
- Check commands by running them, and links and paths by script. Delete stale pages.
- A comment explains why. Fix or remove any that contradicts the code.

## Issues and repo upkeep

Read the whole issue and try to reproduce it before giving an opinion: real, duplicate, needs facts, or works as meant. Security alerts first, then broken main paths. Labels, comments, closing and merging are public actions and need the user's yes.

## Look back

After a hard stretch: what broke repeatedly, what slowed work, which test or rule would have caught it. Choose at most three changes and check them later.
