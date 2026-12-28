---
name: tensor
description: Lay a question, claim or plan out along every dimension that applies instead of flattening it to one yes or no. The axes are always tense (was, is, will be), possibility (0, U, 1) and plausibility (a number counted from witnesses, or U), then the subject's own (who, where, how much, which version). Use on /tensor, "all dimensions", "how likely, then and now", "what are all the ways this could go", and whenever a single verdict would hide something that varies with time, place, who or scale.
---

# Tensor

A tensor here is a table with named axes. One yes or no is a single number given to a question that has axes. This keeps
the axes.

## Do this

1. **Name the axes.** Always these three:
   - **tense**: was, is, will be;
   - **possibility**: 0 (a witness rules it out), U (possible, not seen), 1 (seen, so certainly possible);
   - **plausibility**: how likely, as a number with its bounds, or U.

   Then the subject's own: who, where, how much, which version. List every axis you left out, each with its reason. The
   dimension dropped without a word is the one that bites.
2. **Fill cells from witnesses, not from taste.** For each cell name what shows it: a log, a test, a source.
   - A count gives plausibility: s seen in n tries, with a margin. The Wilson 95% interval is the usual one. Hoeffding's is
     wider and holds whatever the coin: `sqrt(log(2/0.05)/(2*n))` either side of s/n.
   - No count, no number: it is U, and the cell names the observation that would settle it.
   - A "will be" cell is a forecast. Mark it reasoned, never seen.
   - Something seen a while ago fades: `p*exp(-t*log(2)/h)` at age t, only if you have measured the half-life h.
3. **Do the sums with a tool.** An exact calculator is best, such as iDoMath in
   [LeadKit](https://github.com/Justichuu/leadkit). A number no tool worked out this turn is U.
4. **Ask whether it follows.** If the table is used to support a conclusion, check that the conclusion uses it.
5. **Pick the hot cells:** the two or three that would change the decision, each with what would settle it.

## The answer

Lines, not a wide table, so it reads on a phone.

```
/tensor · <subject> · <date>
Axes: tense {was, is, will be} × <axis> {...}
Left out: <axis> (<why>)
  <tense> · <value>: possible <0|U|1> · plausible <s/n>, [<low>, <high>] · <witness>
  <tense> · <value>: possible U · plausible U · settles it: <observation>
Hot cells: <cell>: <what would settle it>
```

One filled cell with the rest U is a true answer. Every cell filled from taste is not.

The toolbox behind the bands is at [chuumind.com/quantum](https://chuumind.com/quantum).
