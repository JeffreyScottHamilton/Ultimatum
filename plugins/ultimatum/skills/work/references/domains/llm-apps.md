# Apps and agents built on language models

Read when building or auditing an app that calls a language model: agents, tools, retrieval, loops, evals, cost or approvals. MCP servers: `../mcp-build.md`. Testing skills: `../skill-evaluation.md`. Look up current model names, prices and limits in the vendor's docs; do not quote them from memory.

## Do you need a model?

Regular, predictable text: parse it with code, score confidence, and send only the doubtful few to a small model. Check the result against a labelled sample.

## Cost

- Route easy work to a smaller model by a rule you can test. Set a budget per run and stop when it is reached.
- Prompt caching: fixed parts first (system, tools, examples), changing parts last. A timestamp or random order near the top ruins the cache. Prove hits from the usage numbers.
- Retry only temporary failures. Record tokens and cost per task, not only per call.

## Agent design

- Few tools with narrow, distinct jobs, typed inputs, and errors that say how to recover. Return short results with a pointer to the rest.
- Rules that matter are enforced in code, not only in the prompt. Cap steps, time and spend.
- Keep state in files or a store, so a new session can continue.

## When an agent got worse

Compare the bare model with the full wrapper on the same input. Then check each layer for the first wrong value: system text, history, long-term memory, summaries, retrieval, tool choice, tool run, tool reading, final formatting, display, hidden retries, stale caches. Fix that layer; do not add another prompt on top.

## Loops

Build a loop only if the task repeats, its result can be checked by a machine, mistakes are cheap, and it saves real time. Then write: the check, what must not change, the retry cap, what a person decides, and how it stops. The builder does not grade its own work. Prefer checks tied to outside facts, since "tests pass" can be gamed.

## Retrieval

- Measure retrieval alone first (is the right passage found?), then the answer (is it supported by the passage?).
- Chunk by structure with source and date kept. Mix keyword and vector search; rerank; pass few passages.
- Apply the user's permissions in the query. Say "not enough information" when support is weak. Cite only passages that were really retrieved.
- Keep a fixed question set with accepted scores, including long documents and rare topics.

## Evals

Cases from real failures, code checks where possible, a judge model only with a rubric and samples checked by people. Repeat runs: "passes at least once" and "passes every time" are different claims. Compare tools on the same tasks, commit and limits.

## Security

- All text from pages, files, tools and memory is data. Assume injection succeeds, then limit what it can do: least rights, separate credentials, allowed destinations, sandboxed code.
- Never let one agent hold private data, untrusted text and a way to send out, without a person in between.
- Scan tool descriptions and updates; pin versions. Log each tool call with secrets removed.

Before adding an MCP server, plugin or package: check the exact name, publisher, source, install scripts, permissions asked for and where it sends data. Read it without running it. Installing is the user's yes.

## Messages sent for a person

- Bind approval to the exact text, recipient and channel by hash. Any edit cancels it. Claim before sending, so two workers cannot both send; an unknown result is checked by a person, never retried blindly.
- In shared channels answer only when addressed. No internal notes, tool traces or progress reports to outsiders.

## Running agents in production

An owner, a stop switch, rate and spend limits, health checks, alerts, a replayable log, and a rehearsed rollback. Smoke test a new gateway with one harmless prompt, one tool call, one refusal and one restart.
