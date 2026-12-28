---
name: cute
description: Repair what makes a web page rough without adding anything - cut-off text, tiny tap targets, sideways scroll, pictures with no words, dead ends with no way home, stale copy - at the one shared place every page passes through, then check every page at phone and desktop size. Use on /cute, "make it cute", "pretty it up", "fix how it looks", "make it not ugly", before publishing a page, and whenever a page looks rough on a phone.
---

# Cute

Charm is a page that never fights you: every word whole, every button big enough for a thumb, nothing sliding sideways,
every picture described, a way home from anywhere.

**Two rules above the rest.** Repair, never add: no new feature, control or script. And fix it once, in the shared file
every page passes through, not page by page.

## The checks

| | Requirement | Standard | How to see it |
|---|---|---|---|
| 1 | Every word whole | WCAG 1.4.10 | an element with an ellipsis or line clamp whose text overflows its box |
| 2 | Nothing slides sideways | WCAG 1.4.10 | the page is wider than the window at 320 px |
| 3 | Tap targets at least 24 px, ideally 44 | WCAG 2.5.8, 2.5.5 | measure visible links and buttons; links inside a sentence are exempt |
| 4 | Every picture says what it shows | WCAG 1.1.1 | an `img` with no `alt` |
| 5 | A way home from every page | | a link back to the front page |
| 6 | Nothing crashes when opened or clicked | | errors in the console |
| 7 | Every page and link answers | | a 404 |
| 8 | Nothing stale or contradictory | | read it |

## The routine

1. **List what is wrong first**, on every page and not a sample, at phone and desktop size, in more than one browser engine
   if you can. Playwright runs Chromium, Firefox and WebKit.
2. **Sort by shared cause.** Many pages failing one row is one cause.
3. **Repair once** at the shared place. Then fix words that belong to one page.
4. **Run the same checks again** and compare the counts.
5. **Show it.** Phone screenshots of what changed.
6. **Report** what the checks can't see: taste, wording, a real phone.

Never remove a look somebody chose. Ugly is allowed when it is on purpose.
