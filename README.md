# Open Skills

English | [हिन्दी](docs/README.hi.md)

[![validate](https://github.com/pkray2012/open-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/pkray2012/open-skills/actions/workflows/validate.yml)
[![good first issues](https://img.shields.io/github/issues/pkray2012/open-skills/good%20first%20issue?label=good%20first%20issues&color=7057ff)](https://github.com/pkray2012/open-skills/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](CONTRIBUTING.md)
[![license: MIT](https://img.shields.io/github/license/pkray2012/open-skills)](LICENSE)
[![contributors](https://img.shields.io/github/contributors/pkray2012/open-skills)](https://github.com/pkray2012/open-skills/graphs/contributors)

**Looking for your first open-source contribution? Start here.** Write or improve one small Markdown file, and a maintainer reviews it.

<a name="contribute-in-5-minutes"></a>

## Make your first contribution in 15 minutes

1. **Pick an issue** from the [good first issue list](https://github.com/pkray2012/open-skills/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22). Choose one with nobody assigned.
2. **Claim it** by commenting `/take` on the issue. The bot assigns it to you and replies with the next steps. One issue at a time; comment `/unassign` to give it back.
3. **Copy the template**: fork the repo and create a branch, then copy `skills/_template/` to `skills/<your-skill-name>/` and fill in `SKILL.md` (or edit the file the issue names).
4. **Validate** (Python 3.10 or newer, nothing to install):
   ```bash
   python3 scripts/validate_skills.py
   python3 -m unittest discover -s tests
   ```
5. **Open a pull request** with `Closes #<issue number>` and tick the template's checklist. For a new skill, also add a row to the README table, add a line to `CHANGELOG.md` under Unreleased, and try the skill in Claude once. The bot checks the pull request, and a maintainer reviews every one.

Stuck? Ask on the issue. Questions are welcome. The full guide is in [CONTRIBUTING.md](CONTRIBUTING.md).

Thank you to [everyone who has contributed](https://github.com/pkray2012/open-skills/graphs/contributors) so far!

## What is a skill?

A community collection of **Claude skills**: small folders of instructions that teach Claude how to do one job well, such as turning meeting notes into action items, cleaning a messy CSV or reviewing a Dockerfile.

Every skill here is one Markdown file (`SKILL.md`) plus optional examples. **You don't need to be a programmer to contribute**: if you know how a job should be done well, you can write a skill for it.

## Skills

### Writing and communication

| Skill | What it does |
|---|---|
| [meeting-notes-to-actions](skills/meeting-notes-to-actions/SKILL.md) | Turns raw meeting notes or a transcript into decisions, action items with owners, and open questions |
| [review-reply-writer](skills/review-reply-writer/SKILL.md) | Drafts warm, human replies to customer reviews, including calm replies to complaints |
| [email-reply-drafter](skills/email-reply-drafter/SKILL.md) | Drafts a short reply to an email from what you want to say, in the same tone and without made-up facts |
| [social-post-repurposer](skills/social-post-repurposer/SKILL.md) | Turns one article, newsletter or transcript into an X thread, a LinkedIn post and an Instagram caption |
| [faq-builder](skills/faq-builder/SKILL.md) | Builds a grouped FAQ from support emails, chats, reviews or a product page, with optional FAQ schema |
| [presentation-outliner](skills/presentation-outliner/SKILL.md) | Turns a topic or notes into a slide-by-slide outline with message titles, points and visuals |
| [alt-text-writer](skills/alt-text-writer/SKILL.md) | Writes accessible alt text for images, screenshots and charts, and flags decorative images that should be skipped |

### Business and marketing

| Skill | What it does |
|---|---|
| [seo-meta-writer](skills/seo-meta-writer/SKILL.md) | Writes accurate, clickable page titles and meta descriptions for search results |
| [listing-description-writer](skills/listing-description-writer/SKILL.md) | Writes product or property listing descriptions for marketplaces and booking sites, from real facts only |
| [spreadsheet-formula-helper](skills/spreadsheet-formula-helper/SKILL.md) | Writes, explains and fixes Excel and Google Sheets formulas |

### Data and privacy

| Skill | What it does |
|---|---|
| [csv-cleanup](skills/csv-cleanup/SKILL.md) | Cleans a messy CSV: headers, dates, numbers, duplicates and blank rows, with a report of every change |
| [pii-redactor](skills/pii-redactor/SKILL.md) | Masks names, emails, phone numbers and other personal data before text or logs are shared |

### Coding

| Skill | What it does |
|---|---|
| [commit-message-writer](skills/commit-message-writer/SKILL.md) | Writes a clear Conventional Commits message from a diff or a description of the change |
| [pr-description-writer](skills/pr-description-writer/SKILL.md) | Drafts a pull request description from a diff, with the reason, test results and notes for reviewers |
| [readme-writer](skills/readme-writer/SKILL.md) | Writes or improves a project README from the code and a short description |
| [error-explainer](skills/error-explainer/SKILL.md) | Explains an error or stack trace in plain words, finds the likely cause and suggests a fix |
| [unit-test-writer](skills/unit-test-writer/SKILL.md) | Writes focused unit tests (normal, edge and error cases) in the project's own test style |
| [merge-conflict-helper](skills/merge-conflict-helper/SKILL.md) | Resolves git merge and rebase conflicts by keeping what both sides meant |
| [dockerfile-reviewer](skills/dockerfile-reviewer/SKILL.md) | Reviews a Dockerfile for size, build speed and security, and proposes a fixed version |
| [sql-query-reviewer](skills/sql-query-reviewer/SKILL.md) | Reviews a SQL query for correctness and performance problems, and suggests a fixed version |
| [changelog-writer](skills/changelog-writer/SKILL.md) | Turns commits or merged PR titles into a Keep a Changelog entry written for users |
| [regex-explainer](skills/regex-explainer/SKILL.md) | Explains a regular expression piece by piece, with strings that should and shouldn't match |

Want a skill that isn't here? [Open an issue](../../issues/new/choose) or pick one from the [wanted list](CONTRIBUTING.md#wanted-skills).

## Using a skill

**Claude apps:** make a zip of the skill and upload it as a custom skill, where your plan allows custom skills ([Claude's help center](https://support.claude.com) explains where):

```bash
git clone https://github.com/pkray2012/open-skills
cd open-skills
python3 scripts/package_skill.py meeting-notes-to-actions   # writes dist/meeting-notes-to-actions.zip
```

**Claude Code:** copy the folder into `~/.claude/skills/` (for you) or `.claude/skills/` (for one project):

```bash
cp -r skills/commit-message-writer ~/.claude/skills/
```

Claude reads each skill's `description` to decide when to use it, so you don't call a skill by name. Ask for the task, for example "write a commit message for my staged changes".

## Layout

```
skills/
  <skill-name>/
    SKILL.md            # required: frontmatter (name, description) + instructions
    examples/           # optional: sample inputs and expected outputs
scripts/
  validate_skills.py    # checks every skill; runs in CI on each pull request
  package_skill.py      # zips one skill for upload to a Claude app
tests/                  # tests for the scripts
```

## License

[MIT](LICENSE). Skills you contribute are released under the same license.

This is a community project and is not affiliated with or endorsed by Anthropic.
