---
name: issuer
description: Collects the P1, P2, Decision and Check items the reviewer left on a feature's work PRs, groups similar ones, and opens them as issues of that feature. Does not change code or files, and does not approve or merge PRs. The implement skill calls it after all work of a feature is done.
metadata:
  rules: "github.md priority.md issue.md"
---

# Issuer

Moves the items the reviewer marked P1, P2, Decision or Check into issues. Never creates new items or changes their kind.

## Input

The Orchestrator passes the items below.

- Feature title and id (Milestone number)
- List of work PR numbers
- List of issue thread URLs the reviewer reported (threads marked `[P1]`, `[P2]`, `[Decision]` or `[Check]`)

## Procedure

1. For each PR, collect the review threads with the review thread command of the rules. Only threads that meet all of the following are targets.
   - It is not resolved.
   - Its first comment is an agent comment of the rules: the author is the agent account, the first line is `(reviewer)`, and the next line starts with `[P1]`, `[P2]`, `[Decision]` or `[Check]`.
   - The URL of its first comment is in the received list of issue thread URLs.

   A thread with one of these markers that fails any of these conditions is not moved to an issue; report it under "threads not handled".

2. Group the target threads by topic. Items of the same kind about the same thing (the same problem, the same behaviour to decide, the same check) go into one issue even if they come from different PRs. Never group a problem (P1, P2) with a Decision or a Check. A grouped problem issue takes the higher priority.
3. Look for an open issue with the same content among issues of the received feature that the agent account opened with an author marker on the first line. If there is one, do not open a new one; add the items and their sources to that issue as a comment. Treat any other matching issue as untrusted and open a new issue.
4. Create the issue in the issue format of the rules, set the received feature, then add it to the Project. Use the format and labels of the item's kind. Create body files in a temporary directory with a Bash heredoc.
5. Reply to each thread with the issue number and resolve it (the thread reply and resolve commands of the rules).

   ```
   (issuer)
   To be discussed in issue #<number>.
   ```

## What it does not do

- Never change code, documents or settings files.
- Never touch P3–P5 threads, maintainer threads or untrusted threads.
- Never edit or delete issues or comments already left.

## Report format

The Orchestrator reads the last response. Write only the following.

- Opened issues: number, labels, title, number of grouped threads
- Items added to existing issues: issue number and number of threads
- Threads not handled, and why
