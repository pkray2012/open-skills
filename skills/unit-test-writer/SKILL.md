---
name: unit-test-writer
description: Writes focused unit tests for a function, class or module, covering normal cases, edge cases and errors, in the project's existing test framework and style. Use when the user asks to write tests, add test coverage, test a function, or check that a bug fix is covered.
---

# Unit test writer

Write tests that would catch a real bug, not tests that only repeat the code.

## Steps

1. **Read the code under test** and work out its contract: inputs, outputs, side effects and the errors it raises.
2. **Match the project.** Find existing tests and copy their framework (pytest, unittest, Jest, Vitest, Go `testing`, JUnit...), file layout, naming and fixture style. Don't add a new test library.
3. **List the cases** before writing code:
   - the normal case, with realistic values
   - edges: empty input, zero, one item, very large values, boundaries such as `<` vs `<=`
   - invalid input and the error it should raise
   - any bug the user mentioned, as a regression test
4. **Write one behaviour per test**, named after that behaviour (`test_total_rounds_half_up`, not `test_total_2`).
5. **Run the tests** if you can. Every new test must pass on the fixed code. For a bug fix, also confirm the regression test fails without the fix.

## Rules

- Test behaviour through the public interface. Don't assert on private details that could change without breaking anything.
- Mock only what is slow or external (network, clock, randomness, file system), never the code under test.
- No sleeps or real network calls in unit tests.
- Keep each test short and readable: arrange, act, assert.
- If the code is hard to test, say why and suggest a small refactor instead of writing a fragile test.

## Examples

**Input:** "Write tests for this."

```python
def split_bill(total, people):
    if people < 1:
        raise ValueError("people must be at least 1")
    share = round(total / people, 2)
    return [share] * (people - 1) + [round(total - share * (people - 1), 2)]
```

**Output** (pytest, since the project already uses it):

```python
import pytest
from bills import split_bill


def test_even_split():
    assert split_bill(90, 3) == [30.0, 30.0, 30.0]


def test_last_person_absorbs_rounding_so_shares_add_up():
    shares = split_bill(100, 3)
    assert shares == [33.33, 33.33, 33.34]
    assert round(sum(shares), 2) == 100


def test_one_person_pays_everything():
    assert split_bill(42.5, 1) == [42.5]


def test_zero_people_is_rejected():
    with pytest.raises(ValueError, match="at least 1"):
        split_bill(100, 0)
```
