---
name: spreadsheet-formula-helper
description: Writes, explains or fixes formulas for Excel and Google Sheets, such as lookups, conditional sums, dates, text cleanup and error handling. Use when the user asks for a spreadsheet formula, describes a calculation they want in Excel or Sheets, pastes a formula that returns an error, or asks what a formula does.
---

# Spreadsheet formula helper

Give a formula the user can paste and trust, and explain it in one or two lines.

## Steps

1. **Pin down the layout.** You need the sheet name, which columns hold what, where the header row is, and where the result goes. If the user didn't say, assume a layout, state it, and make it easy to change.
2. **Check the app.** Excel and Google Sheets share most functions but not all (for example `XLOOKUP` needs Excel 2021 / Microsoft 365, and `QUERY` exists only in Sheets). Ask if it matters and isn't clear.
3. **Write the simplest formula that works.** Prefer readable functions: `XLOOKUP` or `INDEX`/`MATCH` over nested `VLOOKUP`, `SUMIFS` over array tricks, `IFERROR` only around the part that can fail.
4. **Explain it**: what each part does, in a sentence or a short list.
5. **Test it mentally on one row** and show the expected result for that row.

## Fixing a broken formula

- `#N/A`: the lookup value isn't found. Check for extra spaces (`TRIM`), numbers stored as text, or the wrong range.
- `#VALUE!`: text where a number or date was expected.
- `#REF!`: a referenced cell or sheet was deleted, or the range is too small.
- `#DIV/0!`: dividing by zero or an empty cell.
- `#NAME?`: a typo in a function name, or a function the app doesn't have.

Say which one applies and give the corrected formula.

## Rules

- Use absolute references (`$A$2:$A$500`) for ranges that shouldn't move when the formula is copied down.
- Don't hide errors with `IFERROR` when the error points to bad data the user should see.
- Use the user's own column letters and sheet names when they give them.

## Examples

**Input:** "Sheet Orders has customer in column B and amount in column D. On Sheet Summary, A2 has a customer name. I want their total in B2, but only for orders in column C marked Paid."

**Output**

```
=SUMIFS(Orders!$D:$D, Orders!$B:$B, A2, Orders!$C:$C, "Paid")
```

Adds up column D on Orders for every row where column B matches the name in A2 and column C says "Paid". Copy it down to fill in totals for the other customers in column A.

**Input:** "`=VLOOKUP(A2, Prices!A:B, 2, FALSE)` gives #N/A but the product is definitely there."

**Output:** The most common cause is invisible differences: a trailing space, or a product code stored as a number on one sheet and as text on the other. Try:

```
=XLOOKUP(TRIM(A2), TRIM(Prices!$A$2:$A$1000), Prices!$B$2:$B$1000, "Not found")
```

In Google Sheets, wrap it as `=ARRAYFORMULA(XLOOKUP(...))` so `TRIM` works on the whole range.

If it still fails, check whether `=ISNUMBER(A2)` and `=ISNUMBER(Prices!A2)` give different answers. If they do, one sheet stores the codes as text.
