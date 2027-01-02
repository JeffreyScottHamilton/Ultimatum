# Releasing a private project as open source

Read when a private repository or folder is about to become public.

Publishing cannot be taken back. Work on a copy, and let the user do or approve the final push.

## 1. Copy clean

- Copy only the needed files into a new folder with new history. Old history keeps old secrets.
- Leave out `.env*`, keys, dumps, logs, build output, customer data, private notes and editor settings.
- Replace internal names, hosts, addresses, account ids and paths with neutral placeholders. Write `.env.example` with names only.

## 2. Check

Run a scan yourself on the copy (`ult scan`, plus gitleaks if installed), then search for: the company name, people, email domains, private addresses, internal URLs, tokens, and hidden data in images and notebooks. Look in tests, fixtures, comments, lockfiles and commit messages. Any real secret found means: rotate it, not only delete it.

Result: pass, or a list of blockers with `file:line`. Mask the values in the report.

## 3. Rights

Confirm who owns the code. Check that dependency and asset licences allow release and match the chosen licence; keep required notices. The owner picks the licence.

## 4. Package

A README that starts with what it does and one working example, install and test steps tried in a clean folder, LICENSE, how to contribute, how to report a security problem, and CI without private runners or secrets.

## 5. Publish

Show the final file list and the check result. On the user's yes create the repository, with secret scanning and branch protection on. Look at the public page signed out.
