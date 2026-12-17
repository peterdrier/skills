---
name: capabilities
description: 'Lookup table for harness actions in the environment you are in: session or thread id, PR create/link/watch, settling a thread, worktrees, other models, waiting, asking the user.'
when_to_use: Read before searching for a tool or working out how to do one of these. Also on "update capabilities".
---

# Capabilities

Skills say what to do ("watch the PR", "settle the thread"). This says how, per
environment, so no session rediscovers it. Every row was checked in a live
session of that environment.

## Which file

Read each file whose test passes. They stack: a T3 Code thread on the Claude
harness reads both.

| Test | File |
|---|---|
| `$T3CODE_THREAD_ID` is set, or you have `t3_*` tools | [t3-code.md](t3-code.md) |
| `$CLAUDECODE` is `1` | [claude-code.md](claude-code.md) |

No file for where you are (Codex, a Claude cloud session): use the table below
and tell the user the file is missing.

## With no special tools

| To do this | Do |
|---|---|
| Open a PR | `gh pr create` |
| Wait on CI | `gh pr checks <n> --watch`, one run, no hand-written sleep loop |
| Read PR state | `gh pr view <n> --json state,mergeable,reviewDecision,statusCheckRollup` |
| Settle or finish the thread | Nothing to call. Say it is safe to close. |
| Find this checkout's worktree | `git worktree list`, `git rev-parse --show-toplevel` |
| Use another model | Do the work yourself. |
| Ask the user | Ask in the reply and end the turn. |

## Updating

Tools change. On "update capabilities":

1. Edit only the file for the environment you are in. Create it if missing.
2. Compare it against the tools you actually have, including ones listed by
   name only. Add rows for new ones that answer a "how do I" question, fix
   renamed ones, delete rows whose tool is gone.
3. Write a row only after checking it in this session: read the tool's
   definition, or run the command. Mark a row `†` if you saw the name but did
   not read the definition.
4. Update the "Verified" line: date, environment, version.
5. Make the edit in a checkout of `peterdrier/skills`, not in the installed
   plugin copy, which the next update overwrites.
