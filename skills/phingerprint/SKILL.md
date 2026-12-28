---
name: phingerprint
description: Find the marks that signal work and do none. A check with no failing input has never checked anything; a badge is a claim with no witness. Use when asked to find dead controls, tests that cannot fail, green that saw nothing, or whether a guard, validator, flag or label is load-bearing. Also on /phingerprint.
---

# Phingerprint

The sibling of [fingerprint](../fingerprint/SKILL.md), and named for its own
subject. The **ph** in *philosopher* is a Latin workaround for a Greek sound that
left the language sixteen centuries ago. It cannot be heard. It carries nothing
about philosophy and everything about the writer's schooling. Put that badge onto
a word that never had one and you get a *phingerprint*: a mark that looks like
provenance and is decoration.

## The two marks

On [Absent](https://chuumind.com/library/papers/absent/) the word *fingerprint*
appears nine times. The site sets Georgia, declares no `font-variant-ligatures`
anywhere, so the browser default applies and each one opens with a single fused
glyph, **ﬁ**. Nine marks on a page and nobody chose one of them.

That ligature exists because the overhanging terminal of a metal **f** collides
with the tittle of a following **i** and the lead snaps. It solves a physical
problem, it arrives by default, and no author needs naming.

So the two marks are exact inverses, and the difference is the whole skill:

| | signals | does work | author |
|---|---|---|---|
| **ph** | I know the Greek | none | named scholars, deliberately, and in *island* wrongly |
| **ﬁ** | nothing | stops the f breaking the i | absent, and none required |

Silence is not the test. **Load is.**

## The one question

Not *is this mark silent*. Ask:

> **Is there an input that makes this go red?**

Cannot name one → it is a badge. Can name one → **go and break it.**

A check that cannot fail has never checked anything, and it prints the same green
as one that passed. That is why this skill exists.

## Candidate finders

Cheap and mechanical. These locate, they never decide.

```sh
# Guards that swallow: an empty catch is a promise with no body
rg -nU 'catch\s*\([^)]*\)\s*\{\s*\}' ; rg -n 'except[^:]*:\s*pass\s*$'

# Validators that only ever agree
rg -nU '(function|def|const)\s+\w*(validate|verify|check|is[A-Z])\w*[^{]*\{[^{}]*return\s+(true|True)'

# Files with fewer assertions than tests
rg -l 'def test_|\bit\(|describe\(' | while read -r f; do
  t=$(rg -c 'def test_|\bit\(' "$f"); a=$(rg -c 'assert|expect\(|\.should' "$f")
  [ "${a:-0}" -lt "${t:-0}" ] && echo "$f: $t tests, ${a:-0} assertions"
done

# Success announced with no branch above it
rg -n '(console\.log|print|log\.\w+)\([^)]*(success|passed|valid|ok|done)'

# Names that promise, defined once and read never
rg -oN '\b(ENABLE|VERIFY|STRICT|SECURE|VALIDATE|CHECK|SAFE)_[A-Z0-9_]+' | sort | uniq -c | sort -n
```

Also by eye, because no pattern catches them: a flag whose two values produce the
same output, an error message carrying no information, a docstring restating the
signature, a `@deprecated` naming no replacement, a type annotation of `any` on an
exported edge.

## The settler is a break, not a read

This is the part that makes the name true. A skill that lists suspicious patterns
and stops **is itself a phingerprint**: it signals rigour and does none.

For each candidate: make the thing it claims to guard actually wrong, then run it.

- Still green → **1**, confirmed badge. Witnessed.
- Goes red → **0**, it was load-bearing. Say so and move on.
- Could not break it in the time available → **U**, and name what would settle it.

Never promote on the pattern alone.

## Where this is wrong

The evening it was written, this method's own candidate finder was pointed at a file named
`adwall.js`, because the filename reads like a dark pattern and the file contains
an empty `catch`. Both readings were wrong.

The file warns the reader *before* they enter rented space, states plainly that
nothing on the ad wall is checked or recommended "beyond the money", uses
sessionStorage rather than a cookie, sends nothing anywhere, and deliberately
declines to warn twice for one decision. It is a consent gate pointed outward.

And the empty catch is this:

```js
catch (e) { /* private mode: warn again, fine */ }
```

Which is correct, deliberate, and says why. The comment is the whole difference
between a swallowed error and a chosen one, and no regex will ever see it.

So the finder chooses where to look. It never decides what is true. A badge and a
working mark are indistinguishable from the outside; only breaking them separates
the two.

## Bounded

Same cut as fingerprint. This method will generate candidates forever and a list
of everything is a list nobody acts on. Stop at about a dozen, and spend the time
saved on breaking three of them properly rather than listing thirty.

## Reporting

Give the denominator: how many candidates the finders raised, and how many were
actually broken. Those are different numbers and the gap is the finding.

A phingerprint is a guess while it is a pattern match, reasoned once you have
argued from the surrounding code, and seen only after you broke the thing and
watched what colour it went.

A run that reports findings without having broken a single one is **U**, however
many it found.
