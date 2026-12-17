# Claude Code harness

Verified 2026-12-17 inside T3 Code (Agent SDK 0.3.321). Not yet checked in the
plain CLI or a cloud session, where the tool list may differ.

| To get or do this | Use |
|---|---|
| This session's id | `$CLAUDE_CODE_SESSION_ID` |
| Which front end launched the session | `$CLAUDE_CODE_ENTRYPOINT` (`t3-code` in T3 Code) |
| This session's effort level | `$CLAUDE_EFFORT` |
| This session's transcript | `~/.claude/projects/<cwd with every / turned into ->/<session id>.jsonl` |
| Large tool results saved to disk | `~/.claude/projects/<same folder>/<session id>/tool-results/` |
| This project's memory | `~/.claude/projects/<same folder>/memory/` |
| A plugin's own files | `${CLAUDE_PLUGIN_ROOT}` |
| Call a tool that is listed by name only | ToolSearch with `select:<exact name>`, then call it. It is available; do not conclude it is missing. |
| Hand work to a Claude subagent | `Agent`, with `model` and a `subagent_type`. pd's `orch-*` types set model and effort. |
| Ask the user to choose | `AskUserQuestion`, only for a decision that is theirs |
| Run a long command without blocking | `Bash` with `run_in_background: true`. You are re-invoked when it exits. |
