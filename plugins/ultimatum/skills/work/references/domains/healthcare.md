# Healthcare software

Read when software stores patient data or helps with clinical decisions. This is engineering guidance, not medical or legal advice: clinical rules need a qualified clinician's sign-off, and compliance needs the owner's own adviser.

Always add the security overlay: `../security/secure-implementation.md`.

## Patient data

- Write down each field, why it is kept, where it flows and who may see it. Use the least needed.
- No patient data in logs, errors, URLs, analytics, notifications, browser storage, test fixtures or AI prompts. Test with made-up people.
- Access by role and by treating relationship or site, enforced in the database too. Test with a user from another site.
- An append-only audit record for reads as well as writes. Emergency access is allowed, short, explained and reviewed.
- US work: every vendor that touches the data needs a signed agreement (BAA) first, including hosting, email and AI. Other countries differ: ask which rules apply.

## Records

Signed notes are locked; corrections are linked additions. No cascading deletes. Detect two people editing. Store times with a zone, units with values, and coded terms with their code system and version. Keep allergies and patient identity in view.

## Decision support

- Rules are data with a source, version and reviewer, separate from the code.
- Missing weight, age, kidney function or unit means "cannot check", never "safe". Errors are loud.
- Check drug pairs in both directions, by ingredient, and include allergies.
- Severity sets behaviour: critical blocks until a reason is recorded; major needs acknowledgement; minor informs. Critical alerts are never short pop-ups. Track overrides, because too many alerts get ignored.
- Scores such as NEWS2 follow the published table exactly, with tests at each edge and for missing values.

## Release gate

Every test for clinical rules, data exposure and record integrity passes, with no exceptions and no mocked rule engine. Workflow and integration failures are reviewed by a person before release. Report failed or skipped safety checks first.

## Interface

High contrast, large targets, full keyboard use, and never colour alone. Show normal range, trend, time and source with each value.
