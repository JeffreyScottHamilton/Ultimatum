# Perl

Read when the change is in Perl code.

## House rules

- Start modern code with `use v5.36;` (strict, warnings, signatures, `say`). Older floor: `use strict; use warnings;` and unpack `@_`.
- Lexical filehandles, three-argument `open` with an encoding, and check every result (`autodie` helps).
- Be clear about list or scalar context. Return an empty list with a bare `return`.
- Use Moo or the repo's object system; `Try::Tiny` or `try/catch` instead of fragile `eval` checks. Postfix dereference reads best.
- Put named captures and `/x` on any regular expression longer than a few parts.

## Security

- Taint mode (`-T`) for programs that take outside input with extra rights. Untaint by matching an allowed pattern, not by `(.*)`.
- `system` and `open` with a list, never one interpolated string. Two-argument `open` can run commands.
- DBI placeholders for values; column names only from a fixed list.
- Escape output for its context. Avoid string `eval` and `Storable` on outside data. Watch nested quantifiers on long input.
- Resolve paths and check they stay inside the allowed folder.

## Tests and checks

`Test2::V0` or `Test::More`, subtests, fakes for outside services. Run `prove -lr t`, `perlcritic` and `perltidy` with the repo's config, `cover` if installed, and `cpanm --installdeps .` for a missing module. Keep a `cpanfile`.
