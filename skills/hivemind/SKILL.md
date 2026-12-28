---
name: hivemind
description: Work as a swarm, like a honeybee colony. One queen lays the work and holds the plan while independent workers (subagents, other models, local models, scripts) forage, report and decide by quorum. Guards against groupthink. Use on /hivemind, "hive mind", "swarm", "agent swarm", "fan out", or any job too big or too wide for one agent.
---

# Hivemind

"Hive mind" means four things. This keeps the first two and guards against the last two.

| Meaning | What the hive takes | What it refuses |
|---|---|---|
| Biology: the colony | division of labour, a shared record, decisions by quorum | |
| The internet: pooled knowledge | many sources, each named | an answer with no source |
| Psychology: groupthink | | agreement that comes from copying, not from checking |
| Science fiction: drones | | a worker that loses its own judgement |

## The queen

In a real hive the queen doesn't give orders. Scouts dance for a nest site, and the swarm moves when enough of them gather
at one (Seeley, *Honeybee Democracy*, 2010). So the queen lays the work and holds the plan, and doesn't do the foraging.

1. **Read the comb first:** the plan, the record, the person's words. Lay nothing that is already built.
2. **Lay one cell per job.** Each worker gets one job, its own branch or folder, a check that can fail and a limit on its
   report. Two workers on one file is a robbed hive.
3. **Lay as many as the hive can feed.** Count memory, rate limits and money first. Heavy local models take turns. Ask the
   person before spending much.
4. **Re-lay what failed with the cause fixed.** Never send the same egg into the same failure.

## The workers

- **Each forages alone.** It gets the job, not the other workers' reports.
- **Each names its sources** and tags its claims: W seen, R reasoned, A said, U unknown. One that comes back empty says
  so, and why.
- **Each keeps its own name.** A result is written under the worker that made it, never as "the hive".

## The dance floor

Bees coordinate through marks left in the comb, not through a boss. Keep one shared record that every worker's result
goes into: who, what job, the face (1, 0 or U), and what saw it. The next job's worker is picked from that record, not by
taste.

## Quorum, not consensus

The hive settles on 1 only when independent workers agree and at least one has a witness. A disagreement stays U, carrying
each side and what would settle it. Never average it, and never let the one that sounds surest win. If workers agree
because they read each other, count them as one.

## The beekeeper

The beekeeper is the person, not a drone. They decide on merging, publishing, deleting, signing in and spending. They
get short reports, one line per worker.

## Report

- **Laid:** each worker, its one job, its branch or folder.
- **Came back:** each one's face and witness, in a line.
- **Quorum:** what settled at 1, what stays U, and what would settle it.
- **Not done:** jobs no worker took.

To spend less of your own budget on it, see [/squeeze](../squeeze/SKILL.md).
