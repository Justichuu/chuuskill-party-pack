---
name: assay
description: Find a candidate by the rarity of its words, then settle it with an instrument, and report 1, 0 or U. Combines /fingerprint (where to look) with the tool that can settle it. Use on /assay, or when asked to find and verify in one pass - dead controls, never-built asks, claims that need both a search and a check.
---

# Assay

[/fingerprint](../fingerprint/SKILL.md) says **where to look**. An instrument says **what is so**. Neither is a
verdict on its own, and running only the first is how a published test sheet came
to state that the word *drone* appeared nowhere in a visualiser that uses it
twenty-four times.

An assay is one pass of both, and it ends in a face.

## The pass

1. **Find.** `/fingerprint`, either direction. Absent fingerprints are things
   asked for and maybe never built; names appearing once are things built and
   maybe dead. Bound it at about a dozen: the bound is part of the instrument.

2. **Route.** For each candidate, name the tool that would settle it. A control gets driven
   and the state compared either side. A process gets a port or a listing. A
   file's contents get read at that line. A claim about how something looks gets a picture from the renderer that ships.

3. **Drive.** Run it. Not read it, run it. The whole point of combining the two
   is that a fingerprint is a suspicion and an instrument is an answer.

4. **Face.** Report one of three and nothing else:

       1  the candidate is real and the instrument agrees
       0  the candidate is real and the instrument disagrees
       U  no instrument here can settle it, and here is who could

## Never skip step three

A fingerprint plus a plausible story is not an assay, it is a guess wearing two
methods. The failure is specific and has happened: absence of a word taken as
absence of a thing, published, with a status block claiming rigour.

If step three cannot be run (no renderer, no card, no access, or the thing is
visual and nobody is looking), the face is **U** and the report names what would
settle it. A U with an address on it is worth more than a 1 with nothing behind
it.

## Deleting is additive

Most assays of the *once* direction end in a deletion, and a good one adds
something: accuracy or control.

The thing deleted is usually not code. It is a promise that was not true:

- a control shown in a state where it can change nothing
- a readout slot nothing ever fills
- a second definition of a word already defined elsewhere
- a setting whose two values produce the same output

Removing the promise adds accuracy, because a claim stops being untrue, and adds
control, because everything still on the panel now means something. Say which of
the two an assay bought.

## Reporting

Denominators visible: files swept, names or asks considered, how many survived
the cut. Quote the rare words themselves: they are short and they are the
evidence. Then the faces, and for every U the name of whoever or whatever could
turn it into a 1 or a 0.

A fingerprint alone is reasoned. Only step three makes it seen.
