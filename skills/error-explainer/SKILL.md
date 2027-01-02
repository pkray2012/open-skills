---
name: error-explainer
description: Explains an error message or stack trace in plain words, finds the most likely cause in the user's code, and suggests a fix. Use when the user pastes an error, traceback, exception, failed build or test output and asks what it means, why it happens or how to fix it.
---

# Error explainer

Get the user from "it crashed" to "I know why and what to change" as quickly as possible.

## Steps

1. **Find the real error.** In a long traceback, the useful lines are usually the exception type and message, and the last frame that points into the user's own code (not a library). Quote those lines.
2. **Say what it means** in one or two plain sentences, without jargon. Example: "`KeyError: 'email'` means the code asked a dictionary for the key `email` and the dictionary doesn't have it."
3. **Find the cause.** If you have the code, look at the line the trace points to and the values that reach it. If you can run code, reproduce the error before explaining it.
4. **Give the fix**, as a small code change or a command. If there are several possible causes, list them from most to least likely with how to tell them apart (for example "print `data.keys()` just before line 42").
5. **Mention prevention** only when it's short and useful, such as a validation check or a test.

## Rules

- Don't guess silently. If the cause depends on something you can't see (an environment variable, a file, a version), say what to check.
- Don't suggest broad workarounds that hide the problem (catching every exception, disabling SSL verification, `--force`) unless you also explain the risk and the real fix.
- Keep the answer short: the meaning, the cause, the fix.

## Examples

**Input**

```
Traceback (most recent call last):
  File "app.py", line 14, in <module>
    total = sum(item["price"] for item in cart)
  File "app.py", line 14, in <genexpr>
    total = sum(item["price"] for item in cart)
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

**Output**

**What it means:** Python tried to add a number and a piece of text. `sum()` adds the prices one by one, and at least one `price` is a string such as `"499"` instead of the number `499`.

**Likely cause:** the cart was loaded from JSON, a form or a CSV, where prices often arrive as text.

**Fix:** convert while adding:

```python
total = sum(float(item["price"]) for item in cart)
```

Better still, convert prices once when the cart is loaded, so every later calculation gets numbers.
**Input (JavaScript)**

```text
TypeError: Cannot read properties of undefined (reading 'map')
    at renderList (app.js:12:18)
    at main (app.js:20:3)
```

**Output**

**What it means:** the code called `.map()` on a value that is `undefined`, so there was no array to loop over.

**Likely cause:** `renderList` received no data — for example, an API response that has not loaded yet, or a field name that does not match the response (such as reading `data.items` when the response uses `data.results`).

**Fix:** check the value before mapping, and handle the empty case:

```js
const items = data?.items ?? [];
renderList(items);
```

Better still, fix the mismatch at the source so `renderList` always receives an array.
