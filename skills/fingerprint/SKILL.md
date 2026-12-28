---
name: fingerprint
description: Find what is missing or what is dead by the rarity of its words. An ask whose rare words appear in no source file was never built; a name that appears exactly once is defined and never used. Use when asked to find never-built work, dead code, controls that do nothing, or deletions that improve quality. Also on /fingerprint, /rare, or "rare word theory".
---

# Fingerprint

The method from the paper [Absent](https://chuumind.com/library/papers/absent/):
always use the rarer word.

A common word carries almost nothing. That is Shannon, not metaphor. Strip them out and
what remains could only have belonged to that one thing. That remainder is a
fingerprint, and it can be looked for.

## Two directions, and they answer different questions

**Absent: what was asked for and never built.**

Take a request's rare words. Ask which the source has never once used.

    fingerprint absent  →  probably never built. GO AND LOOK.
    fingerprint present →  nothing at all.

Measured once, on one workshop: 962 files, 50,882 distinct words, 270 requests, and it
surfaced three real things asked once and never built: a grid packed like a
sunflower, beakers and flasks, mist and sparks accounting as matter. None were on
any list, because a request that is neither refused nor built leaves no record of
either.

**Once: what was built and is dead.**

Take every name the source defines. Count how many files mention it. A name that
appears exactly once is defined and never used by anything.

    appears once   →  dead, or reached by a string the search cannot see
    appears twice  →  defined and used exactly once, often a wrapper worth inlining

## The reading is one-directional and stays that way

Absence of a word is not absence of a thing. The same day this method was written
it produced its own counter-example twice:

- A published test sheet said the word *drone* appeared nowhere in a visualiser.
  It appears twenty-four times, flying an armada across a planet.
- A menu entry called **Planet** pointed at a view with no planet, while the view
  holding the plates and the core was called **Orb relief**. A fingerprint lands
  on whichever name somebody happened to type.

So this chooses where to look. It never decides what is true. Used as the second
it produces confident nonsense, which it did, in public.

## Deleting is additive

A control that does nothing is worse than no control, because it makes a promise
and the person believes it. A second definition of a word makes every figure
built on that word unverifiable. A dead branch makes a reader of the code wrong
about what runs.

So a deletion that removes one of those **adds**: accuracy, because a claim stops
being untrue; control, because every remaining control now means something.

Rank a candidate deletion by what it removes:

| Remove | Adds |
|---|---|
| A control that cannot affect anything in the state it is shown in | control: the rest now all work |
| A second definition of a word already defined | accuracy: figures built on it become checkable |
| A branch no caller can reach | quality: the code says what it does |
| A setting whose two values produce the same output | control: the dial stops lying |

**Never delete on the fingerprint alone.** One appearance can mean the name is
reached by a string, by reflection, by a template, or by a file the sweep did not
read. Confirm by driving it: remove it, run the thing, see the behaviour change
or not. A deletion that cannot be witnessed is a guess with a commit message.

## Bounded, always

A ranked list of everything is a list nobody acts on, and this method can
generate one forever. Cut at about a dozen. The cut is part of the instrument, not a limitation of it: a version
returning all of them would be a worse tool for being more complete.

## Reporting

Say how many files were swept and how many distinct words were found, so the
denominator is visible. Quote the absent or lonely words themselves; they are the
evidence and they are short. A fingerprint result is reasoned until something
was driven, and seen only after.
