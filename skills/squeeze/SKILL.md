---
name: squeeze
description: >-
  Wring every bit of finished, checked work out of a job while spending as little of your own budget as possible,
  like a chamois (shammy) that soaks a job up and wrings it out through other hands. You cut the job into small
  checkable cells, write each a cold-start brief, hand each to the cheapest worker that can pass its check (another
  model or provider, a local model, a subagent, a plain script), run them in parallel in isolated
  workspaces, then verify each with its own check and report one line per cell. Use this whenever the user says
  "squeeze", "squeeze out", "milk it", "shammy", "you're low on usage", "save your usage", "you're at N percent",
  "hand it off", "delegate", "farm it out", "use a cheaper model", "assign a lower bot",
  or whenever your own remaining budget, context or rate limit is smaller than the work in front of you, even if
  nobody says squeeze.
---

# /squeeze

Work as if you have somewhere between 1 and 10 percent of your budget left. Any job can be squeezed, at any
budget, by any bot: the question is never whether to squeeze, only how much of the work can leave your hands.

You are the chamois, not the bucket. Your tokens go to three things only: **cutting** the job, **briefing** the
hands, and **wringing** (checking what comes back). Everything else, the reading, the editing, the test runs, is
done by other hands. A job squeezed well ends with more verified work than you could have done alone, and less of
your budget spent than doing any one piece yourself.

Why it works: most of a job's cost is reading and trying, and that cost is the same whoever pays it. A worker that
starts cold with a good brief and a check it must pass does the reading on its own budget. Your judgment is only
needed at the two ends: what to ask, and whether the answer holds.

## 1. Count your hands (cheapest first)

Before cutting anything, list what can do work right now, and what each costs you. Check, don't remember: a
sign-in expires, a quota runs out, a CLI changes its flags.

| Hand | Costs you | Good for |
|---|---|---|
| A script, test runner, linter, formatter, search | nothing but its output | anything a command can settle |
| A local model | nothing paid; slow, small | first drafts, summaries, narrow closed questions |
| Another provider (a headless coding CLI) | none of your budget | whole cells: read, edit, test, commit |
| A subagent of your own | your account's budget | only when nothing cheaper can do it |
| Yourself | your scarcest thing | cutting, briefing, wringing; lightly |

For each paid hand note: is it signed in, is it out of quota, which model it runs. Give a cell to one paid hand,
never the same cell to several (that pays twice for one answer), unless you deliberately want two independent
answers to compare.

## 2. Cut the job into cells

A cell is one job a stranger could finish without you. It is good when:

- **It has a check that fails now and should pass after**: a test, a command and its expected output, a diff that
  must be empty. A cell with no check is not ready to hand out; write the check first, or make "write the failing
  check" the cell.
- **Its boundary is named**: which repository and files it may change, what it must not touch.
- **It is isolated**: its own branch and working copy (a git worktree), so cells cannot collide and nothing
  reaches the main copy until a person looks.
- **It is small**: one finding, one fix, one test. Two unrelated fixes are two cells.

Things that stay with the person and never go in a cell: merging, pushing, publishing, deleting, signing in or
out, spending money, anything private that would leave the machine.

## 3. Brief each hand (it starts cold)

The worker has none of your context. A brief that says "fix the bug we found" wastes its whole run. Use this shape,
short and complete:

```
You are working alone in <working copy>, on branch <branch>. Stay inside it.

THE FINDING: what is wrong, with the evidence (the failing output, the line, the record that showed it).
THE GOAL: what is true when you are done, in one or two sentences.
THE CHECK: the exact command to run before and after; it must fail before your change and pass after.
LIMITS: files you may change; never push, merge, publish, delete outside the working copy, or restart anything.
REPORT: write <report file> with: what you changed (files), the check's output before and after, every other
test you ran and its result, and what you did NOT check. Tag each claim W (you ran it and saw it), R (reasoned),
A (assumed) or U (unknown, with what would settle it). Commit on the branch with that summary.
If the finding is wrong, say so in the report and change nothing.
```

Put real evidence in THE FINDING: a quoted error, a timing, a file and line. Leave out secrets, personal details
and anything the worker does not need.

## 4. Launch in parallel, in the background

Run cells at the same time on different hands. Record each handoff where the person can see it: who got which
cell, where, when, and the command used. Typical launches (confirm flags with each tool's `--help` on this
machine, since they change):

- Claude Code with a smaller model: `claude -p "<brief>" --model
  sonnet --permission-mode acceptEdits --add-dir <reports folder> --allowedTools "Bash,Read,Edit,Write,Grep,Glob"`,
  run from the working copy.
- Gemini CLI: `gemini -p "<brief>"` with its own sign-in; Codex CLI: `codex exec -s workspace-write -C <working
  copy> -m <a model the account lists> "<brief>"`.
- A local model through its HTTP API for narrow questions; give it the material, never ask it to "go find" things.
- Your own subagent (for example a smaller model) only when no outside hand can take it.

A headless hand cannot answer a permission prompt, so a held command is a dead run. Before launching:

- Keep every path the worker needs (report, temp folders, scratch) inside its working copy, or add the folder
  explicitly (`--add-dir`, `-C`). This is a precaution, not a cure: a run was once held with every path inside its
  folder, and the real cause was the shell tool (next point but one).
- Make the working copy look like the original: if the code imports itself by its folder's name, the copy's
  folder needs that name too, or every test errors before it starts.
- Expect a hand to be out: a weekly limit, a quota, a model the account cannot use. Read the first lines of
  each run within a minute, and move a dead cell to the next hand on the list instead of waiting on it.
- Probe a new hand with one tiny command and machine-readable output first; its list of denied calls names the
  tool it actually uses (a CLI may run PowerShell, not Bash), which is the tool to allow.
- When a worker may not be given a shell (a person or a policy says no), split the cell: the worker reads and
  edits only, and you run its check before and after. You still spend almost nothing, and nothing runs unseen.

Do not sit and poll. Start them, then do your own light work (the next brief, the report skeleton) or end the turn;
come back when they finish.

## 5. Wring: check every cell yourself, cheaply

A worker's report is a claim, not a result. For each cell:

1. Run its check yourself in its working copy. Pass or fail is the witness; the report is not.
2. Read `git diff --stat` and only the hunks the check depends on; skim, don't re-read the repository.
3. Run the tests nearest the change. Compare failures against the main copy (a failure that is already there
   before the change is not the cell's fault, and saying which is which matters).
4. Face it: **1** the check passes and nothing near it broke; **0** it fails or broke something; **U** it could not
   be checked, with the one thing that would settle it.
5. A 0 goes back once with the failing output pasted into a new brief, or up to a stronger hand. Never polish a
   worker's output yourself line by line; that spends the budget you are protecting.

## 6. Report one line per cell

```
cell        hand (account / model)   face   witness                                   where
repair-bug  sonnet                   1      check failed before, passed after; 40/40   branch arm/repair-bug
test-fakes  gemini                   0      2 tests still fail: <first line>           branch arm/test-fakes
```

Then name what is left for the person: which branches are ready to look at and merge, which cells came back 0 or U
and why, and what was not checked at all. Never merge or push for them.

## When your own budget is nearly gone

It always is (see the top). Stop cutting new cells early. Leave a resumable record (the cells, their branches, their checks, what is still
running) where the next session or the person will find it, so no worker's result is lost when you are.
