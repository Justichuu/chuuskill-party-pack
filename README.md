# ChuuSkill Party Pack

33 skills that make a bot check its work, admit what it doesn't know, and clean up after itself. Two of them are morons.

> *mōrós pháos, molybdoûs!*

Each skill is one plain text file, `SKILL.md`. Nothing here runs by itself, and there's no account or key.

## Install

In Claude Code:

```
claude plugin marketplace add Justichuu/chuuskill-party-pack
claude plugin install party@chuuskill
```

Restart Claude Code, then type `/party:marty`. Or say "call Marty".

Anywhere else, copy the folders you want from `skills` into the place your bot reads skills from. Some skills point to each
other, so copying all of them works best. You can also paste one `SKILL.md` into a chat.

## Start with these

- **[marty](skills/marty/SKILL.md)** tests an answer and unclogs whatever hid the failure. Marty is literally a moron, so he
  assumes nothing and looks.
- **[luis](skills/luis/SKILL.md)** is his brother with the vacuum. He moves leftovers to a dated trash folder instead of deleting them.
  **[bros](skills/bros/SKILL.md)** sends both.
- **[squeeze](skills/squeeze/SKILL.md)** gets the most checked work out of the least usage.
- **[human](skills/human/SKILL.md)** answers what you meant, not only what you typed.
- **[hate](skills/hate/SKILL.md)** says the one thing it hates, then asks before fixing it.

## Find

- **[fingerprint](skills/fingerprint/SKILL.md)** finds missing or dead work by its rare words.
- **[phingerprint](skills/phingerprint/SKILL.md)** finds checks that can't fail.
- **[assay](skills/assay/SKILL.md)** finds something, then settles it.
- **[chuucheat](skills/chuucheat/SKILL.md)** takes the shortcut and says so.
- **[somehow](skills/somehow/SKILL.md)** is a moron with serendipity. It trips over the odd thing and writes down how.
- **[astonish](skills/astonish/SKILL.md)** finds the one true link that surprises.
- **[chrono](skills/chrono/SKILL.md)** digs through code with no history.

## Think

- **[ask](skills/ask/SKILL.md)** gives only questions.
- **[fair](skills/fair/SKILL.md)** answers without leaning.
- **[r2r](skills/r2r/SKILL.md)** picks the best way, from the root to the route.
- **[stone](skills/stone/SKILL.md)** walks one idea until it's true, false or unknown.
- **[tensor](skills/tensor/SKILL.md)** looks at every side instead of one yes or no.
- **[u](skills/u/SKILL.md)** keeps "unknown" from turning into "no" in code.
- **[deepthink](skills/deepthink/SKILL.md)** asks a model on your own computer for a second opinion.
- **[forensic](skills/forensic/SKILL.md)** works out sizes from pictures and drawings.
- **[mime](skills/mime/SKILL.md)** reads gestures and does what they mean.

## Build

- **[sniper](skills/sniper/SKILL.md)** makes one small fix at one cause.
- **[hivemind](skills/hivemind/SKILL.md)** runs many agents without groupthink.
- **[notch](skills/notch/SKILL.md)** gets something playable before planning it to death.
- **[artistic](skills/artistic/SKILL.md)** makes a picture by a method you can name.
- **[jester](skills/jester/SKILL.md)** writes jokes a stranger gets.
- **[chuumerge](skills/chuumerge/SKILL.md)** knows every way to merge.

## Check and clean

- **[method](skills/method/SKILL.md)** measures a claim, then tries to break it.
- **[chaos](skills/chaos/SKILL.md)** shakes what shouldn't matter to see what falls off.
- **[gray](skills/gray/SKILL.md)** makes the unknown look unknown.
- **[cute](skills/cute/SKILL.md)** repairs a rough web page and adds nothing.

## Run the pack

- **[master](skills/master/SKILL.md)** picks which skill to use.

## What it can't do

These are instructions. They work when the bot follows them. The tests check that the files load, the links work and
nothing private slipped in. They don't check how well a bot does with each skill.

## Party guests

More skills live in their own repos: [LeadKit](https://github.com/Justichuu/leadkit) (tags claims and does exact math),
[ChuuSort](https://github.com/Justichuu/chuusort) (puts things in order),
[Victor](https://github.com/Justichuu/victor) (searches by meaning),
[Swapit](https://github.com/Justichuu/swapit) (find and replace, with a receipt) and
[Ponytail-Neckbeard](https://github.com/Justichuu/ponytail-neckbeard) (the laziest code that works).

The sources each skill leans on are named inside it. Free under [A License](LICENSE), per the Law of A: any person, any purpose, all of it. Or MIT, if
you'd rather. More at [chuumind.com](https://chuumind.com).

> "ChuuMind"
>
> "What is it?"
>
> "It is."

**ChuuMind Is**
