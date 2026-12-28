---
name: forensic
description: Rebuild a real thing on the computer (a PC, a part, a room) from evidence that already exists - photos, makers' drawings, standards, the system's own parts list and exact math - with nothing new measured. Use on /forensic, on asks to work out sizes from pictures or blueprints, and before placing or sizing any part of a model of something real.
---

# Forensic

Work back from traces to where everything was. The evidence is usually already on disk. When it runs out, a U names the
one picture or drawing that would settle it, and you fetch it or ask for it.

## Evidence, strongest first

Each part takes the tag of its weakest evidence, and the model is coloured by it.

| Tag | Colour | What it is |
|---|---|---|
| S | blue | a drawing: a standard or a maker's spec sheet, read at its own line or figure |
| W | green | seen: measured in a photo against a ruler in the same photo, or read from the system |
| T | yellow | a standard form whose size is fixed (a 120 mm fan, a 3.5-inch drive) but whose place isn't |
| R | orange | reasoned from contact and gaps between parts already placed |
| U | grey | not known yet; name what would settle it |

## The chain

1. **Pick one origin** that the drawings use, and write every place as a chain of numbers from it. If something is off,
   move it in one place, never patch it part by part.
2. **Drawings first.** Find the standard or the maker's sheet. Pull numbers with `pdftotext`. When a figure is drawn
   lines, render it with `pdftoppm -r 400` and crop.
3. **Photos second.** Rulers are parts of known size in the same plane. For points a, b, c, d on one line, the cross-ratio
   `(c - a)(d - b) / ((c - b)(d - a))` is the same in the photo and in the world, so three known points give the fourth.
   Read pixel positions with a tool; a position read by eye is a guess, with its spread. Known points in one photo can
   also give where the camera stood, and then every pixel is a ray from the lens.
4. **Contact and gaps third.** Parts that touch fix each other. Two parts can't share space. A gap between known faces
   bounds what fits there.
5. **Do the sums exactly**, and check a boundary from both sides.

## The gate

Two pieces of matter can't be in the same place, so an overlap means one of two places is wrong. The exception is a part
of the other, like the gold contacts on a card: list those narrowly, part by part. Run the overlap check after every
build. A pair the check couldn't test is unchecked, never a pass. Then show a picture coloured by evidence.

Before calling a place known, say what the model assumed, what the person assumed, and what would show either wrong. A
drawing gives every hole a board could have, not which ones this board uses.
