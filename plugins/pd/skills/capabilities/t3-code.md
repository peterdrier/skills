# T3 Code

Verified 2026-12-17 on T3 Code server 0.1.16, Claude Code harness. `†` = name
seen in the tool list, definition not read.

On the Claude harness each tool is `mcp__t3-code__<name>` and most are listed
by name only. Load one with ToolSearch `select:mcp__t3-code__<name>`, then call
it. A tool listed by name is available; do not conclude it is missing.

Most tools take an optional `threadId` and default to this thread.

## Where am I

| To get | Use |
|---|---|
| This thread's id | `$T3CODE_THREAD_ID` |
| Machine label, server version, free disk, CPU and memory | `t3_environment_read` |
| T3 Code's data folder | `$T3CODE_HOME` (settings in `userdata/settings.json`, worktrees in `worktrees/`) |
| This thread's worktree path and branch | `t3_worktree_status` |

## Pull requests and issues

Use these, not `gh`, when they are listed.

| To do this | Use |
|---|---|
| Open a PR | `pull_request_create` (`title`, `body`). Pushes the branch and links the PR. |
| Link a PR opened or pushed another way | `link_pull_request`, or `link_pull_requests`† for several. Do it as the next call. |
| Wait on CI and review | `watch_pull_request`, then end the turn. `until: "checks"` to hand the PR to the user, `"merged"` when you will merge it. No sleep, polling, or `gh --watch`. Do not call it again on a wake. |
| Stop waiting | `unwatch_pull_request`, before handing back or asking the user. |
| List this thread's PRs | `list_thread_pull_requests` |
| Read, reply, review, update, merge | `pull_request_read`†, `pull_request_respond`†, `pull_request_review`†, `pull_request_update`†, `pull_request_merge`† |
| CI logs, rerun a check | `ci_logs`†, `ci_rerun`† |
| Issues | `create_issue`†, `read_issue`†, `comment_on_issue`†, `set_issue_state`†, `list_issues`†. `link_issue`† for each issue you take on or file. |

## Threads

| To do this | Use |
|---|---|
| Settle this thread (done for now) | `t3_thread_organize` with `action: "settle"`, as the last tool call. It applies at turn end. |
| Snooze, archive, pin | `t3_thread_organize` (`snooze` needs `snoozedUntil`) |
| Find another thread | `t3_thread_search` (`query`), `t3_thread_list`† |
| Read another thread | `t3_thread_read` (`threadId`). Do this before answering about it. |
| Message another thread, wait for its run | `t3_thread_send`†, `t3_thread_wait` |
| See questions a thread is waiting on | `t3_pending_request` with `action: "list"` |
| Start a new top-level thread | `t3_thread_launch`. Only when the user asks for a new thread. |
| Continue this thread on another machine | `t3_thread_handoff`†. Machines: `t3_environment_links`†. |

## Worktrees

| To do this | Use |
|---|---|
| Move this thread into a new worktree | `t3_worktree_handoff` (`branch`), as the last call of the turn |
| Remove a worktree | No tool. T3 Code removes worktrees itself only if Settings → Worktrees → Cleanup is on (`storageCleanup` in `settings.json`; off by default). Otherwise `git worktree remove <path>` from the main checkout. |

## Other models and waiting

| To do this | Use |
|---|---|
| Hand work to another provider's model, or to a child in its own checkout | `orchestrator_capabilities` once per thread, then `delegate_task` (`task`; `isolation: "worktree"` for its own checkout). Keep the `taskId`. |
| Hand work to the same provider's model | The harness's own subagent tool, not `delegate_task`. |
| Get or stop a delegate | `task_status` after it wakes you, never to poll. `task_cancel` to stop. |
| Wait on a background shell | `t3_background_wait` with `taskIds`, before ending the turn |
| Run something later or on a schedule | `schedule_task` (`prompt`, `schedule`) |

## The user

| To do this | Use |
|---|---|
| Get a password, token, or login | `request_secret`, not a chat question |
| Show text they must read before the turn ends | `send_to_user` |
| Show a chart or visual in the thread | `html_preview`†, then `html_render` |
| Drive a browser, when asked | `preview_status`†, then `preview_open`† |
