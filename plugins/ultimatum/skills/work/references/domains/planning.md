# Product thinking and decisions

Read when it is unclear what to build or which way to go: a vague idea, a hard choice, a spec, or a record of decisions. Feature plans: `../feature-planning.md`. Specs and tickets: `../craft/mattpocock/spec-and-tickets.md`.

## Is it worth building?

Who has the problem, how often, what do they do today, and what is the smallest thing that proves they care? Name what would make you stop. If there is no answer, suggest a test before code.

## From vague to checkable

Turn the wish into: outcome, who, main path, what must not change, limits, and 3 to 7 acceptance points a test or a person can judge. Ask only the questions that change the result, each with your suggestion.

## Hard choice

Look at it from four sides: the plain case for it, the strongest case against, the simplest option, and what users or operators would feel. Write each view before comparing them. Then give one recommendation, the main risk, and what would change your mind. This is thinking in one session; use helper agents or other models only when the user asks.

## Decision record

One page in the repo's existing place: date, status, context, decision, options turned down and why, and consequences. Never rewrite an old one; add a new one that replaces it. Record only choices that are costly to reverse.

## Capability plan

For a larger goal list the capability, rules that always hold, data, interfaces, failure cases and open questions. Then cut it into slices that each work from end to end.

## Long plans

Each step has a goal, files, check and way back, and can be read cold by a new session. Mark what can run in parallel. After each step compare the plan with reality and change the plan openly.
