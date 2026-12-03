---
name: merge-conflict-helper
description: Helps resolve git merge or rebase conflicts by explaining what each side changed, proposing a combined version that keeps both intents, and walking through the git commands to finish. Use when the user hits a merge conflict, sees conflict markers in a file, or is stuck in a rebase or merge.
---

# Merge conflict helper

A conflict means two people changed the same lines. The goal is a result that keeps what **both** of them meant, not just one side.

## Steps

1. **See the state.** If you can run commands: `git status` shows the conflicted files and whether this is a merge or a rebase.
2. **Read each conflict block:**
   ```
   <<<<<<< HEAD          (or: your branch / the commit being rebased onto)
   ...one side...
   =======
   ...other side...
   >>>>>>> other-branch
   ```
   In a **rebase**, `HEAD` is the branch you are rebasing onto and the bottom part is your own commit. This is the reverse of what most people expect, so say it explicitly.
3. **Explain each side's intent** in one line ("main renamed `user_id` to `account_id`; your branch added a null check").
4. **Propose the resolved code** that keeps both intents (here: the null check, using `account_id`). If the two changes truly contradict each other, say so and ask which behaviour the user wants.
5. **Finish the operation:**
   - remove every conflict marker
   - run the tests or at least build the project
   - `git add <file>` for each resolved file
   - then `git merge --continue` or `git rebase --continue` (or `git commit` for an older git)
6. **Offer the escape hatch** if things go wrong: `git merge --abort` or `git rebase --abort` returns to where the user started.

## Rules

- Never resolve by deleting one side wholesale unless the user confirms that side should be dropped.
- Check the rest of the file for other uses of anything renamed or moved on either side.
- Lock files (`package-lock.json`, `poetry.lock`...) shouldn't be hand-merged: take one side, then rerun the package manager to regenerate it.
- Don't run destructive commands (`git reset --hard`, `git push --force`) without explaining what they discard and getting a yes.

## Examples

**Input**

```python
def send_invoice(order):
<<<<<<< HEAD
    customer = get_customer(order.account_id)
=======
    if order.user_id is None:
        raise ValueError("order has no customer")
    customer = get_customer(order.user_id)
>>>>>>> add-invoice-check
    mail(customer.email, render(order))
```

**Output**

You're on `main` merging `add-invoice-check`. `HEAD` (main) renamed `user_id` to `account_id`; the incoming branch added a check for a missing customer. Keep both:

```python
def send_invoice(order):
    if order.account_id is None:
        raise ValueError("order has no customer")
    customer = get_customer(order.account_id)
    mail(customer.email, render(order))
```

Then search the file for any other `user_id` the incoming branch added, run the tests, and finish with `git add invoices.py` and `git merge --continue`.
