---
name: spend
description: Estimate the API list-price equivalent of a Codex session, including linked subagents, from local session records. Use when asked what a session or orchestrated run cost, for a per-agent cost breakdown, or where its tokens went.
---

# Session spend

Run the adjacent `scripts/spend.py` with Python from the project directory:

```text
python <path-to-this-skill>/scripts/spend.py [<session-id> | <rollout-path>] [--log]
```

With no argument, the script uses `CODEX_THREAD_ID` (or `CODEX_SESSION_ID`) to select the active Codex thread when available, then follows its parent links to include the root and linked subagents. If neither variable is available, it falls back to the latest root session for the current working directory. Pass an explicit session ID or rollout path when reporting a different session.

Show the printed Markdown table verbatim, in chat and in any PR comment: one row per agent, with the Agent column and every other column kept. Do not rebuild, merge, or summarize it into your own table, even when there is only one row. Report the estimated total and only issues specific to the run, such as missing usage or an unpriced model. Omit standard caveats and explanations from chat and PR comments. Agent is the thread's title for the main session and the task name for each subagent. Separate top-level threads are not part of the report; run it on each one. Task turns are outer agent tasks, not individual model/tool iterations; a long autonomous task can contain thousands of model responses. Response counts come from per-response usage records, which are summed for cost independently of the task-turn count. Cumulative-only fallback reports cannot determine response counts. Briefly explain any missing usage, unknown models, or incomplete agent linkage that the report flags. Do not read full rollout files into model context; the script streams them and prints only the summary. If the script cannot identify the intended session, ask for its session ID or path.

The dollar estimate uses Standard API list prices. Check current official OpenAI model pricing before updating the rate table.

Use `--log` only when the user requests a persistent spend history; it appends a summary to `~/.codex/spend-log.jsonl`.
