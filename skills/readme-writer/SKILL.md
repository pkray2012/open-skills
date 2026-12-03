---
name: readme-writer
description: Writes a new README or improves an existing one for a software project, from the code and a short description of what it is for. Use when the user asks for a README, says their README is weak or out of date, or is preparing a repository to be shared or open-sourced.
---

# README writer

A README answers, in this order: what is this, why would I use it, how do I install it, how do I use it, and how do I help.

## Steps

1. **Read the project.** Look at the package manifest (`package.json`, `pyproject.toml`, `Cargo.toml`, ...), the entry point, the CLI help or main API, any existing docs, the license file and CI config.
2. **Find the real commands.** Install, run and test commands must come from the project (scripts in the manifest, the Makefile, CI steps), not from guesses.
3. **Write these sections**, skipping any that don't apply:
   - Title and a one-sentence description of what it does and for whom
   - A short example: the smallest command or code snippet that shows it working, with its output
   - Installation
   - Usage, covering the 2-4 most common tasks
   - Configuration, if there are options or environment variables
   - Contributing and running the tests
   - License
4. **Improving an existing README:** keep what is correct, fix what is out of date with the code, and list what you changed.

## Rules

- Every command in the README must be one you found in the project or ran yourself. If you couldn't confirm one, mark it with a `TODO: confirm` comment.
- No badges, logos or links you can't verify.
- Don't promise features the code doesn't have.
- Keep it short: a README is a front door, not the manual. Link to longer docs.

## Examples

**Input:** a Python CLI `tidyname` with `pyproject.toml` defining the script `tidyname = tidyname.cli:main`, an `argparse` CLI with `--dry-run` and a `PATH` argument, tests run by `pytest` in CI, MIT license. The user says it "renames messy file names to clean lowercase ones".

**Output**

````markdown
# tidyname

Renames messy file names to clean, lowercase, hyphenated ones.

```console
$ tidyname --dry-run ~/Downloads
"My Report (Final) v2.PDF" -> "my-report-final-v2.pdf"
```

## Install

```bash
pip install .
```

## Usage

- Preview the changes: `tidyname --dry-run PATH`
- Rename the files: `tidyname PATH`

## Development

```bash
pip install -e .
pytest
```

## License

MIT
````
