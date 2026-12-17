---
name: catch-up
description: 'Get back into an old thread: drop and clean up obsolete work, or modernize it and summarize where it stands.'
when_to_use: Use when the user says "catch up" or "catch me up".
---

# Catch Up

Get the user back into flow on an old thread with minimal cognitive load, or
clear it out if the work is no longer needed.

A "catch up" request authorizes closing this thread's own PRs/issues, posting
the teammate handoff comment, rebasing with `--force-with-lease`, cleaning up
task-started resources, removing this thread's worktree and local branch, and
settling on Drop. Never merge or close a teammate's PR. Use
`pd:leaving-pr-comments` for every GitHub comment.

The tool names below are T3 Code's. Anywhere else, or if one is not where you
expect, `pd:capabilities` has the equivalent.

## 1. Check if the work is still needed

Fetch latest `origin` and verify against live GitHub and the current default
branch:

- Was our PR already merged or closed?
- Does the problem still exist on the default branch (not fixed, removed, or
  obsoleted by newer architecture)?
- Is a core teammate already further along (merged fix or further-along open
  PR)?
- Is it still significant enough to deserve the user's attention?

Choose **DROP** only when the evidence is clear. Choose **CONTINUE** when the
work is still needed or when dropping is a borderline call.

## 2A. DROP — close, notify, clean up, settle

1. **Close:** Close this thread's open PR(s) and obsolete issues we opened,
   with a one-line reason. If closing in favor of a teammate's *open* PR, leave
   the shared bug/feature issue open for their PR to close.
2. **Notify:** If closed in favor of a teammate's open PR, comment on their PR
   saying ours (link it) was closed in favor of theirs and asking them to let
   the user know directly if theirs won't merge.
3. **Clean up:** Leave nothing of this thread behind, running or on disk.
   - **Processes:** Stop task-started processes and resources (dev servers,
     watchers, tunnels, preview processes, temp databases/branches) strictly
     by recorded handle (task ID, PID after checking its command line,
     DB/branch name) — never by port, process name, or pattern. In T3 Code,
     call `unwatch_pull_request` if watching.
   - **Disk:** This thread's worktree must not outlive it. Remove any
     disposable worktrees it made now. For the thread's own worktree:
     - *Leave it to T3 Code* when in T3 Code, the tree is clean, and automatic
       cleanup covers settled threads: `storageCleanup` in
       `$T3CODE_HOME/userdata/settings.json` sets `worktreeSettledAfterDays`
       or `worktreeAfterDays`. T3 Code then removes it on its own schedule
       after the thread settles.
     - *Otherwise remove it yourself* (cleanup off or unset, which is the
       default; a dirty tree, which T3 Code would keep forever; or not in T3
       Code). Find the path with `t3_worktree_status` or `git worktree list`,
       then from the main checkout run `git worktree remove <path>`,
       `git branch -D <branch>`, and `git worktree prune`, and confirm the
       path is gone. Do this as the last shell step: the session's own
       directory goes with it. If the thread worked in the main checkout
       instead, switch it back to the default branch and delete the branch.
   - **Uncommitted or unpushed changes:** If they are this thread's own
     leftovers from the dropped work (already in the merged PR, or obsolete
     with it), discard them with `git worktree remove --force`. If anything
     looks like the user's own edits or work that exists nowhere else, keep
     the worktree and name the files. Never `rm -rf` a worktree path.
   - Leave shared data and anything this thread did not create untouched.
4. **Settle:** If every close, comment, and removal succeeded, call
   `t3_thread_organize` with `settle` as your last tool call when in T3 Code,
   then post a brief receipt that says what was removed from disk and what was
   left for T3 Code's cleanup. If you removed the worktree because cleanup is
   off, add one line: Settings → Worktrees → Cleanup would do this
   automatically. On any failure, or if anything of this thread's will stay on
   disk with nothing scheduled to remove it, say exactly what and why, and
   leave the thread unsettled.

## 2B. CONTINUE — modernize and ELI5

1. **Modernize:**
   - Check base-branch changes since divergence for conceptual conflicts
     (changed APIs, invariants, or deleted/moved paths) — a clean rebase does
     not prove the implementation still fits.
   - If the goal still holds but the implementation no longer fits, stop before
     pushing and note the smallest credible rewrite in the ELI5.
   - Otherwise rebase onto the freshly fetched base (use a disposable worktree
     if the active one has uncommitted user edits), verify intent with
     `git range-diff`, run focused checks for the touched area, and push with
     `--force-with-lease` against the pre-rebase head SHA. Remove the
     disposable worktree once the push lands.
   - With no PR yet, rebase a clean local branch onto latest base and leave
     dirty edits untouched.
2. **ELI5:** Leave the thread unsettled and summarize in plain English so the
   user can scan it in 15 seconds (no commit logs or diff play-by-play):
   - **What this is:** one sentence on the problem and why it still matters.
   - **Where it's at:** PR/issue link, what's built, rebase/rework status, and
     live CI/review state.
   - **What's left:** 1–3 bullets on actual blockers or remaining work.
   - **Next step:** one concrete action or single decision, recommendation
     first.
