---
name: regex-explainer
description: Explains a regular expression piece by piece in plain words, says what it really matches (including surprises), and gives strings that should and shouldn't match. Use when the user pastes a regex and asks what it does, why it matches or misses something, or whether it is right.
---

# Regex explainer

Take one regular expression and explain it so someone who doesn't read regex can trust it, change it, or see why it fails.

## Steps

1. Find out the flavour: JavaScript, Python, PCRE, Go, POSIX `grep`/`sed`, or a tool like VS Code search. Look at the code around the regex, or ask if it changes the meaning (lookbehind, `\d` with Unicode, named groups). Note any flags (`i`, `m`, `s`, `x`, `g`).
2. Say in one sentence what the whole pattern matches.
3. Break it into pieces in order, one row each: the piece, then what it means in plain words. Group the pieces that belong together, like a character class with its quantifier.
4. Say how it is anchored: does it have to match the whole string (`^...$`, `fullmatch`) or can it match part of one? This is the most common source of bugs.
5. Give 3 to 5 strings that match and 3 to 5 that don't, including the edge cases (empty string, trailing space, the longest and shortest allowed input). If you can run code, test every one with the right flavour and only list results you checked.
6. List surprises: things it accepts that look wrong, or rejects that look right. Offer a fixed pattern only when the user's goal is clear, and test it on the same strings.

## Rules

- Plain words first, regex terms second: "one or more digits (`\d+`)".
- Don't rewrite the pattern unless asked or unless it is clearly broken for the stated goal.
- Warn about catastrophic backtracking when you see nested quantifiers like `(a+)+` or `(.*)*` on user input.
- Regex can't validate everything: say so for full email addresses, real calendar dates or HTML, and suggest a parser or library check.

## Examples

**Input**

```
^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$
```

The user says: "Python. Does this validate dates?"

**Output**

It matches text shaped like a date in `YYYY-MM-DD` form, and only that, with nothing before or after.

| Piece | Meaning |
|---|---|
| `^` | start of the string |
| `\d{4}` | exactly four digits: the year |
| `-` | a dash |
| `(0[1-9]\|1[0-2])` | month `01` to `12` |
| `-` | a dash |
| `(0[1-9]\|[12]\d\|3[01])` | day `01` to `31` |
| `$` | end of the string |

Matches: `2026-12-19`, `1999-01-01`, `2026-02-31`

Doesn't match: `2026-13-01` (month 13), `26-12-19` (two-digit year), `2026-1-05` (month needs two digits), `2026-12-19 ` (trailing space)

**Surprise:** `2026-02-31` matches. The pattern checks the shape, not the calendar, so 31 February and 31 April pass. To check real dates, parse it after the regex: `datetime.date.fromisoformat(s)` raises an error for `2026-02-31`.
