---
name: chaos
description: Shake what must not matter (order, names, seeds, timing, inputs, paths, a service going down) and plant known faults, seeded so every run repeats, to find hidden coupling and checks that cannot fail. Use on /chaos, "shake it", "does it still hold if", fuzz, mutation test, random order, flaky tests, and before calling a check or a fix solid.
---

# Chaos

Pick one thing that shouldn't matter, change it, and see what breaks. Whatever breaks was leaning on it.

## Do this

1. **Steady state.** Name the check that passes now. No passing check, no chaos: find the check first.
2. **The axis.** Name one thing that must not matter: order, names, seed, timing, input, path, machine, a service going
   down. One axis per run, so a break points at one cause.
3. **The copy.** Shake a copy, a worktree or a sandbox. Never live state.
4. **The control.** Plant one known fault where the check should see it. A check that misses a planted fault is blind,
   whatever else it said. Remove the plant afterward and show it is gone.
5. **Shake.** Use a seed, print it, and cap the time.
6. **Call it.** 1: it held and caught the plant. 0: it broke, and that coupling is a target for
   [/sniper](../sniper/SKILL.md). U: it missed the plant or couldn't run; name what would settle it.
7. **Report** the axis, the seed, the plant, each result, and what wasn't shaken.

## Where each kind comes from

| Use | The idea |
|---|---|
| Chaos engineering | "experimenting on a system in order to build confidence in the system's capability to withstand turbulent conditions in production" ([principlesofchaos.org](https://principlesofchaos.org/)) |
| Fuzzing | feed "invalid, unexpected, or random data" to a program ([Wikipedia](https://en.wikipedia.org/wiki/Fuzzing)) |
| Mutation testing | plant small faults; a test that fails on none of them checks nothing |
| Random test order | shuffle the tests to find ones that depend on each other ([pytest-randomly](https://github.com/pytest-dev/pytest-randomly)) |
| Metamorphic testing | when no right answer is known, check how the answer should change when the input does |
| Property-based testing | check a rule over generated inputs ([Hypothesis](https://hypothesis.readthedocs.io/)) |
| Blind judging | replace names with stand-ins, so a judge reads the answer and not who gave it |

## What it is not

- Not evasion. It shows a weakness to its owner. Never run it against a system that isn't yours.
- Not a sweep. One axis, one copy, one report.
- Not permission for anything live or public.
