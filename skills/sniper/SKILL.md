---
name: sniper
description: Scoped repair. Survey for targets (each one a check that fails now), name what could go wrong before firing, make one small change at one cause, confirm it with a control, and report. Use on /sniper, "repair", "fix it", "scoped", "surgical", or whenever something is broken and the ask names no target.
---

# Sniper

One shot, at one target, after the area is surveyed. Everything else is reading.

## 1. Read first, change nothing

Read the project's rules, its handoff or to-do notes, the person's own words about the problem, and the latest commits.
If other people or agents work here, find out who is in which files.

## 2. Survey: list the targets

A target is a check that fails now, with its output. A smell is not a target: find its check first. Take what the person
asked for first, then what fails in front of them, then the rest.

## 3. Name what shoots back

| What shoots back | Check before firing |
|---|---|
| Someone else in the same files | the files' last commits and who has them open |
| A live user the change hits | what a restart or a deploy interrupts; say it in one line |
| A step that is the person's | publishing, deleting, spending: list exactly what would happen, and ask |
| Your own test rig | a temp folder inside the project can pick up the project's own settings and fail falsely |
| An auto-saver or formatter | take the "before" from a commit made before you started |
| A slow or busy machine | run heavy work in the background, or wait |
| A refusal | a permission said no: stop and say so; never route around it |

## 4. One shot

Make the smallest change at the cause, not at the symptom. Wire up what already exists before writing anything new. Run
the target's tests before the change, so the baseline is seen.

## 5. Confirm

- The failing check passes.
- A control: the old code fails the new test. A test that can't fail checks nothing.
- A second, independent witness where there is one: a recount another way, the live page, a second tool.
- Something visual gets a screenshot, at the size people use, and somebody looks at it.

## 6. Report

One line of result. Then each claim that matters, tagged W (seen), R (reasoned), A (said) or U (unknown). Say what you
didn't check and what waits on the person.

## What it is not

Not a sweep: one target per shot, and the rest stay listed. Not a rewrite: if the fix needs two causes repaired, it was
two targets.
