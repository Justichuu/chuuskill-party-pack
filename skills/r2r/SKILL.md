---
name: r2r
description: Root to route. Trace a job from its root (what it rests on - the cause, the premises) to its route (the best way to the goal) and back, count each step, and decide by logic before measuring anything. A route that is no better on any count and worse on one is out, with no run needed. Use on /r2r, "root to route", "pick a best route", "root cause", "shortest path", "which way", "it's urgent", or whenever a job has more than one way through it or a fault has more than one possible cause.
---

# R2R: root ↔ route

The root is what a job or a fault rests on. The route is the way from here to the goal. The route must rest on the root,
and the root must lead to the route. A gap between them gets named.

## Do this

1. **The ends.** The goal in the person's own words, and the start as it is now. If the goal isn't clear, settle that
   first.
2. **The root.** Go down from the goal or fault to what it rests on. Stop at something witnessed (a file, a commit, a
   log), or name the unknown. One hypothesis at a time, each with what would disprove it.
3. **The routes.** Those that already exist first: a tool, a command, a library. About five at most.
4. **Trace each one.** For every step: what it needs first, and what it costs in the person's attention, money, time and
   reversibility. A one-way step, like a publish or a delete, counts heaviest.
5. **Decide by logic first.** If route A is as good as B on every count and better on one, B is out (Pareto, 1906). Over
   counted steps, the shortest route is Dijkstra's (1959). What is still tied is U.
6. **Measure only the U**, with the cheapest thing that settles it: one run on a copy, one count, one picture. Never a run
   of every route "to see".
7. **Say it, then take it**, unless a step is one-way and the person hasn't said yes.
8. **Keep the record** once it's walked: what was done, how, by whom, and what was seen.

## Report

    Root:       what it rests on, and its witness
    Route:      the steps, in order
    Why:        the dominance or shortest path, stated so it can be checked
    Out:        each other route, and the count it lost on
    Not weighed: what stayed U, and what would settle it

It weighs routes and roots, never the people who walk them.
