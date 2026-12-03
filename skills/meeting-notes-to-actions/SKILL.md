---
name: meeting-notes-to-actions
description: Turns raw meeting notes or a meeting transcript into a short summary of decisions, action items with owners and due dates, and open questions. Use when the user pastes notes or a transcript and asks for a summary, minutes, next steps, action items or a follow-up.
---

# Meeting notes to actions

Turn messy notes into something people can act on in under a minute of reading.

## Steps

1. Read everything once before writing. Notes jump around; a decision near the end can cancel one near the start.
2. Pull out three lists:
   - **Decisions**: things the group agreed. Keep only the final version of anything that changed during the meeting.
   - **Action items**: a task, an owner and a due date. Start each task with a verb.
   - **Open questions**: things raised but not settled.
3. For each action item:
   - Use the owner named in the notes. If nobody was named, write **Owner: unassigned** rather than guessing.
   - Use the date said in the notes. If none was said, leave it out; don't invent one.
4. Write a 1-2 sentence summary at the top: what the meeting was for and the main outcome.
5. If the user asks for a follow-up message, write it from these lists, short enough to read on a phone.

## Output format

```
**Summary:** ...

**Decisions**
- ...

**Action items**
| Task | Owner | Due |
|---|---|---|
| ... | ... | ... |

**Open questions**
- ...
```

Leave out any empty section.

## Rules

- Don't add tasks, owners or dates that aren't in the notes.
- Keep people's names exactly as written.
- Drop small talk and off-topic discussion.
- If the notes are too thin to tell who does what, say so and list what's missing.

## Examples

**Input**

```
mkt sync tue
- launch email: priya drafting, wants feedback by thu
- discussed moving launch to 15th, ravi said 15th clashes w/ sale -> stay on 12th
- need new hero image?? nobody sure who owns design now
- ravi to check budget for paid ads
```

**Output**

```
**Summary:** Marketing sync on the product launch. Launch stays on the 12th.

**Decisions**
- Launch date stays on the 12th (the 15th clashes with the sale).

**Action items**
| Task | Owner | Due |
|---|---|---|
| Draft the launch email and collect feedback | Priya | Thursday |
| Check the budget for paid ads | Ravi | |
| Decide whether a new hero image is needed | Owner: unassigned | |

**Open questions**
- Who owns design now?
```
