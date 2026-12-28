---
name: chrono
description: Read a codebase with no git history (a zip, a dump, one flattened file) like a dig. Split it into unnamed authors by style and into layers by where old and new structure meet, then order the layers into a timeline, each date a range with its anchor. Use on /chrono, "who wrote this", "how did this file get like this", "how old is this code", legacy or undocumented code, and before trusting any story of how code evolved.
---

# Chrono

The parts are known work. Software archaeology is "the study of poorly documented or undocumented legacy software
implementations" ([Wikipedia](https://en.wikipedia.org/wiki/Software_archaeology)). Telling authors apart by code style
is code stylometry (Caliskan-Islam et al., USENIX Security 2015). This puts them together, and marks what it can't know.

## The dig

1. **Style.** Per function, note indentation, braces and quotes, naming, error handling (none, bare, logged, typed),
   comment voice and rare words. Cluster into Author A, B, C. A cluster is a style, not a person: one person drifts over
   years, and two people can share a formatter.
2. **Layers.** Look where structure meets structure that didn't expect it: an adapter around an old interface, two HTTP
   clients, a callback beside a promise, dead branches still wired. Order the layers by what wraps what.
3. **Friction.** Cross the authors with the layers. A friction point is one place, `file:line`, where code assumes
   something the code it calls doesn't do.

## Evidence

| Tag | In code |
|---|---|
| S | a spec or changelog, read at its own line (the release that added a feature) |
| W | seen in the code at `file:line` by a tool, never by eye |
| T | a known form: a framework's boilerplate, a generator's stamp |
| R | reasoned from contact: what wraps what |
| U | not known; name the changelog or file that would settle it |

The code as it runs now is layer 0, and every layer is a chain back from it. If B wraps A but A's earliest date is later
than B's, one of them is placed wrong. The exception is copied-in old code sitting inside a newer layer.

## Dates are ranges

Text holds no calendar. It holds anchors:

- **Not before**: a language feature or library the code uses has a first release (f-strings: Python 3.6; `async`/`await`
  in JavaScript: ES2017).
- **Not after**, which is weaker: the code still relies on something that was later removed.

A date is `[not before, not after]` with each anchor named and its release looked up. With no anchor, the date is U.
Order without dates is still worth a lot.

## People

Describe the code, never the person. No "junior", no "senior". Authors stay letters. Never link a cluster to a real name,
account or email: the paper above calls this method a privacy threat to anonymous contributors, and it is right.

## Prove it before trusting it

- **The control.** Run it on a repository whose history you know, with `.git` held back, and score the layers and authors
  against the real log. Until that has run, every timeline is U.
- **Shake the surface.** Reformat a copy, then rename its locals. Signals that vanish were formatting, not authorship.
- **Plant one.** Paste in a function from another project. It should come back as a new author or layer.

## Report

One line of result. One table: layer, date range with anchors, authors, friction points. Then the story, one line per
layer. Then what wasn't read and what the control scored.
