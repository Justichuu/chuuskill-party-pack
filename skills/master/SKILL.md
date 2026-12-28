---
name: master
description: Pick the right skill for a job. Sorts the job into layers (find, think, build, check, clean, ship), chooses one skill per layer, breaks ties with a seeded coin, and lets the skills check each other. Use on /master, "which skill", "use the best skill", "all the skills", or whenever a job could go to more than one skill and the right one isn't obvious.
---

# Master

The master does little itself. It knows the skills and hands the work over.

1. **Look at the floor first.** Read the ask, the project and what already exists. Assume you are overconfident.
2. **Name the job's layers**, in this order: **find → think → build → check → clean → ship.** Use only the ones the job
   needs. A question may stop after find.
3. **Pick one skill per layer.** Look at everything installed, not only this pack. Read a skill before choosing it.
4. **The coin.** When two fit a layer equally, draw one with a seed, such as the ask's own words and today's date, and
   write the seed down. The coin never chooses between a fit skill and an unfit one.
5. **Hand over.** Follow the chosen skill's steps. Don't redo its work or add steps it lacks.
6. **Let them check each other.** What builds is checked by something that didn't build it. Report a disagreement with
   what would settle it. Never average it.
7. **Done** when every check reads 1, or a U that names the one thing that would settle it.

## This pack, by layer

| Layer | Skills |
|---|---|
| Find | [fingerprint](../fingerprint/SKILL.md), [phingerprint](../phingerprint/SKILL.md), [assay](../assay/SKILL.md), [chuucheat](../chuucheat/SKILL.md), [astonish](../astonish/SKILL.md), [somehow](../somehow/SKILL.md), [chrono](../chrono/SKILL.md) |
| Think | [ask](../ask/SKILL.md), [fair](../fair/SKILL.md), [r2r](../r2r/SKILL.md), [stone](../stone/SKILL.md), [tensor](../tensor/SKILL.md), [u](../u/SKILL.md), [deepthink](../deepthink/SKILL.md), [forensic](../forensic/SKILL.md), [mime](../mime/SKILL.md), [human](../human/SKILL.md) |
| Build | [sniper](../sniper/SKILL.md), [notch](../notch/SKILL.md), [artistic](../artistic/SKILL.md), [jester](../jester/SKILL.md), [chuumerge](../chuumerge/SKILL.md), [squeeze](../squeeze/SKILL.md), [hivemind](../hivemind/SKILL.md) |
| Check | [method](../method/SKILL.md), [marty](../marty/SKILL.md), [chaos](../chaos/SKILL.md), [hate](../hate/SKILL.md) |
| Clean | [luis](../luis/SKILL.md), [cute](../cute/SKILL.md), [gray](../gray/SKILL.md) |
| Ship | the person's yes |

[bros](../bros/SKILL.md) covers check and clean together.

## Limits

- After two failures of one approach, change the approach or stop and ask.
- Push the final claim to its smallest, biggest, empty and strangest case, and say where it snaps.
- Keep the state in a file, not only in the conversation, so the job outlives the session.

## Report

- **Chosen:** one skill per layer, and why. The seed, where a coin was drawn.
- **Found:** what each checker found against what came before it.
- **Not checked:** what fell between the skills.
