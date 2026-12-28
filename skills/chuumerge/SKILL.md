---
name: chuumerge
description: Every way to merge, and when to use each - git merge-tree preflight, fast-forward, three-way, cherry-pick, patch and squash, plus merging disagreeing answers and merging records. Use on /chuumerge, "merge this", "which kind of merge", or when resolving branches, conflicting results or two copies of a record.
---

# ChuuMerge

## Branches

| Kind | Reach for it when | Command |
|---|---|---|
| Preflight | you want to know if it conflicts without touching the disk | `git merge-tree --write-tree --name-only A B` (exit 0 clean, 1 conflict) |
| Fast-forward | the branch sits straight on top of the base | `git merge --ff-only <branch>` |
| Three-way | both sides moved | `git merge --no-ff <branch>` |
| Cherry-pick | you want exactly one commit | `git cherry-pick -x <sha>` |
| Patch | the change comes from another checkout | `git format-patch -1 <sha> --stdout \| git apply --3way` |
| Squash | many small steps should land as one | `git merge --squash <branch>` |

1. **Never merge into a dirty tree.** `git status --porcelain` is empty first.
2. **Use a worktree, not a stash,** to try a merge: `git worktree add ../try <branch>`.
3. **The preflight must be able to fail.** The old three-argument `git merge-tree <base> A B` can exit 0 on a conflict. Run
   your preflight once on two branches you know conflict before trusting a clean result.
4. **Run the tests after the merge.** Two changes can merge cleanly and still break each other.
5. **Look before removing a worktree.** `git worktree remove` takes ignored files with it, a `.env` among them. Check
   `git status --porcelain --ignored` first.
6. **Pushing is the person's call.**

## Answers

When several checkers answer one question: 1 when all of them hold and at least one saw it, 0 when all fail, U until they
agree. Keep each side and name what would settle it. See [/u](../u/SKILL.md).

## Records

Merging two copies of a log or ledger never overwrites. Join them by time and a hash of the content, drop exact repeats, and
keep both versions where they differ.
