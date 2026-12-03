---
name: commit-message-writer
description: Writes a clear git commit message in the Conventional Commits format from a diff, staged changes or a description of the change. Use when the user asks for a commit message, asks to commit their changes, or pastes a diff and asks what to call it.
---

# Commit message writer

Produce one commit message that tells a reviewer what changed and why, in the Conventional Commits format.

## Steps

1. Read the change. If you can run commands, use `git diff --staged` (or `git diff` if nothing is staged). Otherwise use the diff or description the user gave.
2. If the repo has a history, look at a few recent messages (`git log --oneline -10`) and follow its conventions: types, scopes, capitalisation, issue references.
3. Pick the **type**:
   - `feat`: new behaviour a user can notice
   - `fix`: a bug fix
   - `docs`, `test`, `refactor`, `perf`, `style`, `build`, `ci`, `chore`: as their names say
4. Pick an optional **scope**: the area of the code, such as the module or package name.
5. Write the **subject line**: `type(scope): summary`, imperative mood ("add", not "added"), no full stop, at most about 72 characters.
6. Write a **body** only when the why isn't obvious from the subject: what was wrong, why this fix, anything a reviewer should know. Wrap at about 72 characters.
7. Add **footers** when needed: `BREAKING CHANGE: ...` for incompatible changes, and `Closes #123` when the user mentions an issue.

## Rules

- Describe the change, not the process ("fix rounding in totals", not "changes after review").
- One commit message per logical change. If the diff mixes unrelated changes, say so and suggest splitting it.
- Never invent an issue number or a reason the diff doesn't support. Ask if the why is unclear and matters.
- Don't list every file; the diff already shows that.

## Examples

**Input** (diff summary): in `cart.py`, `total()` now rounds to 2 decimals with `Decimal.quantize(ROUND_HALF_UP)` instead of `round()`; a test for 0.125 → 0.13 was added. The user says it fixes issue #41.

**Output**

```
fix(cart): round totals half-up instead of to even

round() uses banker's rounding, so a total of 0.125 became 0.12.
Totals now use Decimal.quantize with ROUND_HALF_UP, which matches
what customers see on receipts.

Closes #41
```

**Input**: "I renamed the `--out` flag to `--output` in the CLI and removed `--out`."

**Output**

```
feat(cli)!: rename --out to --output

BREAKING CHANGE: --out is removed. Use --output instead.
```
