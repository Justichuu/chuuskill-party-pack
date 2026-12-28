---
name: gray
description: Make the unsettled look unsettled. Whatever cannot be checked is greyed, dimmed, yellowed or marked U at the place a person looks, never left rendering as though it were settled. Use on /gray, /grey, when handling a U, or when a control, readout, lamp or figure might be shown in a state where it cannot be trusted.
---

# Gray

[/fingerprint](../fingerprint/SKILL.md) finds where to look, and
[/assay](../assay/SKILL.md) settles it and returns a face. Neither says what to do
when the face is **U**, and that is the common case.

This does. **A thing that cannot be settled must look that way at the place
somebody reads it.** Not in a log, not in a comment, not in the reply. At the
control, the readout, the lamp, the cell.

## The rule this exists to enforce

A check that found nothing and a check that could not see anything print the same
green. Grey is the fix, and it is a display problem rather than a logic problem.
The code usually already knows. The screen is what lies.

Three faces, three appearances, and the third is never allowed to borrow either
of the others:

| Face | Means | Looks like |
|---|---|---|
| **1** | measured, and it holds | live, lit, full colour |
| **0** | measured, and it does not | marked, red, struck through, stated |
| **U** | could not be measured here | grey, dimmed, yellow, disabled, `U` |

## Where it applies

- **A control in a state where it can change nothing.** Grey it. A live slider
  showing a number is a promise, and a person believes it. Seen once: a wave
  control moved and reported a value in every view, including those where
  its code cannot run.
- **A lamp or an indicator.** Green means both faces are 1. Not-green is two
  different states and must be two colours: red for an observed no, yellow for
  cannot see. Yellow is never promoted by time alone.
- **A test.** A face of U with the reason attached, and never counted as a pass.
  An instrument that disagrees with itself settles nothing: two readings taken
  with no elapsed time between them that differ by 289,354 of 339,202 bytes is a
  renderer, not a finding.
- **A figure in a document.** A number with no witness is said as an opinion or as
  reasoning, not as something seen. A column that cannot be filled is left out
  rather than written `n/a`, because an empty ruled column invites a figure later from
  somebody who was not there.
- **Age.** Something true when it was written and unchecked since is greying, not
  grey.

## What a U must carry

A grey thing states **what would settle it**. A U with an address on it can be
cured by anyone who reads it; a bare U is just a shrug that survived review.

    U  this machine cannot build the planet: the round view renders only when
       the graphics card can draw it, and this one can't. On a machine with a
       real card this test runs.

Good. It names the instrument, the reason, and who can turn it into a face.

    U  could not determine

Useless. Delete or fix.

## Never promote

The single failure this exists to prevent: a U shown as a 1 because nothing
disagreed with it. Silence is not agreement, an empty error list is not a pass,
and a check that did not run is not a check that succeeded. If nothing looked, it
is grey, however long it has been quiet.

Its opposite is equally forbidden: a U shown as a 0. "Not measured" is not
"broken", and reporting it as broken sends somebody to repair working code. That
happened twice in one day: a word absent from a search read as a feature
absent from the program, and a control that could not be reached read as a
control that did not work.

## Both spellings

`/gray` and `/grey` are the same skill. Neither is wrong.
