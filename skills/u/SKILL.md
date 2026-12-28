---
name: u
description: Three-valued logic (1, 0, U) as a coding skill. Unfold an unknown instead of folding it into true or false, and make every unknown name what would settle it. Use on /u, "ternary logic", "unfold not fold", tri-state values, or when code handles unsettled values, missing data, checks that couldn't run, or one thing that can be read two ways.
---

# U: unfold, not fold

**Folding** is turning an unknown into a plain true or false (`bool(u)`, `u ?? false`, defaulting to 0). It disguises "we
don't know" as an answer and throws away the reason. **Unfolding** keeps the unknown, with its reason and what would settle
it.

```python
# Folded: an unknown becomes a false "no"
def is_ready(node):
    return bool(check_node(node))

# Unfolded: 1, 0 or U, each with its reason
def is_ready(node) -> tuple[str, str]:
    if not node.connected:
        return ("0", "disconnected")
    witness = probe(node)
    if witness is None:
        return ("U", "the probe isn't available here; run it on a host that has one")
    return ("1", f"seen by {witness}")
```

## The tables (Kleene, 1938)

| NOT | |
|:-:|:-:|
| **1** | 0 |
| **0** | 1 |
| **U** | U |

| AND | 1 | 0 | U |
|:-:|:-:|:-:|:-:|
| **1** | 1 | 0 | U |
| **0** | 0 | 0 | 0 |
| **U** | U | 0 | U |

| OR | 1 | 0 | U |
|:-:|:-:|:-:|:-:|
| **1** | 1 | 1 | 1 |
| **0** | 1 | 0 | U |
| **U** | 1 | U | U |

A known failure settles AND. A known pass settles OR. Otherwise an unknown stays unknown.

## The rules

1. **A bare U is refused.** Never return `None` or `"U"` without saying what was looked at, with what, and what would settle
   it.
2. **A 1 needs a witness** other than the code reporting on itself.
3. **Old evidence fades.** With nothing fresh, the answer is U, never a guess.
4. **Show it as unknown.** In the interface, a U is grey, not green and not red. See [/gray](../gray/SKILL.md).

## U branches

Unfolding grows one branch for each thing that would settle it. A branch that dies is kept as a 0, not erased.

```python
return ("U", "the probe isn't available here", {
    "1 if": "the probe answers ready",
    "0 if": "the probe answers disconnected",
})
```

## Two readings

When one thing can be read two ways (two characters that look alike, two clocks, a story and its rival), work out both. If
they give the same face, it stands. If they differ, it is U, carrying each reading and what would kill one of them.

## Counting in three faces

How many three-faced digits hold every pattern of n bits? Count with whole numbers, because a rounded logarithm can fold an
edge case away.

```python
def ubits_for(bits: int) -> int:
    k, room, need = 0, 1, 2 ** bits
    while room < need:
        k, room = k + 1, room * 3
    return k

assert ubits_for(1024) == 647 and ubits_for(8) == 6 and ubits_for(0) == 0
```

The code, in several languages, is at [Justichuu/u](https://github.com/Justichuu/u).
