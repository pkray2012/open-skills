# Open Skills

A community collection of **Claude skills**: small folders of instructions that teach Claude how to do one job well, such as writing a changelog, reviewing a SQL query or turning meeting notes into action items.

Every skill here is one Markdown file (`SKILL.md`) plus optional examples. **You don't need to be a programmer to contribute**: if you know how a job should be done well, you can write a skill for it.

> New to open source? This repo is built for first contributions. Every open issue labelled **good first issue** is small, clearly scoped and reviewed quickly. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Skills

| Skill | What it does |
|---|---|
| [commit-message-writer](skills/commit-message-writer/SKILL.md) | Writes a clear Conventional Commits message from a diff or a description of the change |
| [meeting-notes-to-actions](skills/meeting-notes-to-actions/SKILL.md) | Turns raw meeting notes or a transcript into decisions, action items with owners, and open questions |
| [csv-cleanup](skills/csv-cleanup/SKILL.md) | Cleans a messy CSV: headers, dates, numbers, duplicates and blank rows, with a report of every change |
| [readme-writer](skills/readme-writer/SKILL.md) | Writes or improves a project README from the code and a short description |
| [error-explainer](skills/error-explainer/SKILL.md) | Explains an error or stack trace in plain words, finds the likely cause and suggests a fix |
| [unit-test-writer](skills/unit-test-writer/SKILL.md) | Writes focused unit tests (normal, edge and error cases) in the project's own test style |
| [merge-conflict-helper](skills/merge-conflict-helper/SKILL.md) | Resolves git merge and rebase conflicts by keeping what both sides meant |
| [spreadsheet-formula-helper](skills/spreadsheet-formula-helper/SKILL.md) | Writes, explains and fixes Excel and Google Sheets formulas |
| [review-reply-writer](skills/review-reply-writer/SKILL.md) | Drafts warm, human replies to customer reviews, including calm replies to complaints |
| [seo-meta-writer](skills/seo-meta-writer/SKILL.md) | Writes accurate, clickable page titles and meta descriptions for search results |

Want a skill that isn't here? [Open an issue](../../issues/new/choose) or pick one from the [wanted list](CONTRIBUTING.md#wanted-skills).

## Using a skill

**Claude apps:** zip the skill's folder (for example `commit-message-writer/`) and upload it as a custom skill, where your plan allows custom skills. [Claude's help center](https://support.claude.com) explains where.

**Claude Code:** copy the folder into `~/.claude/skills/` (for you) or `.claude/skills/` (for one project):

```bash
git clone https://github.com/pkray2012/open-skills
cp -r open-skills/skills/commit-message-writer ~/.claude/skills/
```

Claude reads each skill's `description` to decide when to use it, so you don't call a skill by name. Ask for the task, for example "write a commit message for my staged changes".

## Layout

```
skills/
  <skill-name>/
    SKILL.md          # required: frontmatter (name, description) + instructions
    examples/         # optional: sample inputs and expected outputs
scripts/
  validate_skills.py  # checks every skill; runs in CI on each pull request
tests/                # tests for the validator
```

## Contributing

Contributions of every size are welcome: a new skill, a better example, a fix to unclear wording, a translation, or an improvement to the validator. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

AI-assisted contributions are welcome too. Please say in your pull request if a tool such as Claude helped, and check the result yourself before submitting.

## License

[MIT](LICENSE). Skills you contribute are released under the same license.

This is a community project and is not affiliated with or endorsed by Anthropic.
