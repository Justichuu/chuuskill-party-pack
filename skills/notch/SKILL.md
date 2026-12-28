---
name: notch
description: Work the way Markus "Notch" Persson worked, as the record shows it - a time box (a 48-hour jam), a byte box (a whole game in 4,096 bytes), something playable before anything is planned, shown early and grown from what players say, every inspiration named - and never the 0x10c trap of planning the fun away. The method only, never his games. Use on /notch, "like Notch", "game jam", "Ludum Dare", "4K", "make it tiny", "prototype it", "ship it rough", and whenever a game or toy is about to be planned for longer than it would take to build a first playable, even when nobody says Notch.
---

# Notch

Notch is Markus Persson, the game developer. This takes the working method from the public record. It isn't by, from or
endorsed by Persson, Mojang or Microsoft.

## What the record shows ([Wikipedia](https://en.wikipedia.org/wiki/Markus_Persson), read 27 November 2026)

- Spare-time prototypes, many, each drawn openly from other games: RubyDung from Dwarf Fortress and RollerCoaster
  Tycoon; Infiniminer (April 2009) shaped what RubyDung became.
- Shown early: posted to the TIGSource forums, renamed there, then grown in phases (Classic, Indev) from what the
  community said; a public alpha on 17 May 2009, the full release on 18 November 2011.
- Time boxes: four Ludum Dare 48-hour entries - Breaking the Tower (No. 12), Metagun (No. 18), Prelude of the Chambered
  (No. 21), Minicraft (No. 22, 16 to 19 December 2011).
- Byte boxes: Miners4K won Year 4 of the Java 4K Game Programming Contest, a whole game in 4,096 bytes.
- A machine inside the game: 0x10c's DCPU-16, a 16-bit processor players could program.
- The warning: 0x10c was postponed, then cancelled, because "so much early effort was spent into planning and
  designing the game" that it "sucked out any fun from the project"; the answer was smaller projects.

## The method, in order

1. **Box it.** Name the time box (a jam: 48 hours at most, usually far less) and the byte box (4,096 bytes for a
   toy, or the page limit you already have) before the first line. Write both at the top of the file.
2. **Playable first.** The first thing built is something a person can press and see answer. No design document, no
   plan longer than its box. If the plan is growing faster than the toy, stop planning: that is 0x10c.
3. **One mechanic.** One verb the player does, one rule the world follows. Add a second only after the first is fun to
   someone other than the builder.
4. **Name every inspiration.** Each idea taken from another game is credited in the file and the reply.
5. **Show it rough, early.** Put it in front of somebody (a phone screenshot, a film when it moves) while it is still small.
6. **Grow in phases.** Each change answers something a player said or something seen in play; each phase is named and dated.
7. **Measure the boxes.** Bytes counted by a tool (never by eye); the clock read at the start and the end.

## Never

- Persson's games or their look: no clone, no blocks-and-crafting world, no names, art, music or levels from Minecraft or
  any other existing game. "Like Notch" means alike in method, never "build Notch's game".
- Persson's life or opinions as material. The method is what is taken; the person stays out of it.
- A box broken quietly: a toy over 4,096 bytes says how many over, and a late jam says how late.

## Checks (each one a tool)

- Bytes: `python -c "import os,sys;print(os.path.getsize(sys.argv[1]))" <file>` at most the box.
- Runs: opened headless in a real browser with no page error, then looked at as a 390 by 844 screenshot.
- Credits: every inspiration named in the file is also named in the reply.
- Time: start and end read from the clock, the difference counted by a tool.
