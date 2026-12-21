---
name: csv-cleanup
description: Cleans a messy CSV or spreadsheet export (headers, dates, numbers, duplicates, blank rows, stray whitespace) and reports every change it made. Use when the user shares a CSV that is messy, won't import, has mixed date or number formats, or asks to clean, tidy, normalise or deduplicate tabular data.
---

# CSV cleanup

Return a clean CSV plus a short report, so the user can trust what changed.

## Steps

1. **Look before changing.** Report the row and column count, the delimiter, the encoding if it looks odd, and a few problems you see.
2. **Headers:** trim spaces, make them unique, and use one style (`snake_case` unless the user wants another). Keep a mapping of old → new names.
3. **Rows:** remove fully blank rows. Remove exact duplicate rows and say how many.
4. **Text cells:** trim leading and trailing spaces. Don't change case unless asked.
5. **Numbers:** remove thousands separators and currency symbols into a separate note, so `₹1,20,000` becomes `120000`. Watch for European formats (`1.234,56`) and ask if a column is ambiguous.
6. **Dates:** convert to ISO `YYYY-MM-DD`. If a column could be day-first or month-first (`03/04/2026`), check other rows for a value over 12 to decide; if you still can't tell, ask.
7. **Missing values:** leave them empty. Never fill them with guesses.
8. If you can run code, do the cleanup in code (for example Python with pandas or the csv module), not by hand, so large files are handled exactly.

## Output

1. The cleaned CSV (as a file if you can create files, otherwise in a code block if it is short).
2. A change report:

```
Rows: 1,204 → 1,187 (12 blank, 5 duplicates removed)
Headers renamed: "Cust Name " → customer_name, "AMT" → amount
amount: removed "₹" and thousands separators in 1,187 cells
order_date: converted from DD/MM/YYYY to YYYY-MM-DD
Needs your decision: column "ref" mixes numbers and text in 3 rows (rows 18, 77, 901)
```

## Rules

- Never drop a row that has any data unless it is an exact duplicate, and say how many were dropped.
- Never change a value's meaning: if a conversion is uncertain, leave the value and list it under "Needs your decision".
- Keep the original column order.

## Examples

**Input**

```
Name ,Joined,Fee
 Asha Rao ,03/04/2026,"1,500"
Vikram,15/04/2026,2000
,,
 Asha Rao ,03/04/2026,"1,500"
```

**Output**

```
name,joined,fee
Asha Rao,2026-04-03,1500
Vikram,2026-04-15,2000
```

Report: 4 data rows → 2 (1 blank row and 1 duplicate removed). Headers renamed: "Name " → name, "Joined" → joined, "Fee" → fee. joined: read as DD/MM/YYYY because "15/04/2026" has a day over 12, converted to YYYY-MM-DD. fee: removed thousands separators.

**Example: European number format**

In many European locales the comma is the decimal mark, so exports use a
semicolon between columns instead: `1.234,56` means one thousand two hundred
thirty-four point five six.

**Input**

```
item;qty;price
Kabel, 2 m;3;1.234,56
Stecker;10;9,90
Monitor;1;12.000,00
```

**Output**

```
item,qty,price
"Kabel, 2 m",3,1234.56
Stecker,10,9.90
Monitor,1,12000.00
```

Report: delimiter changed from `;` to `,`. price: read as European format
(dot for thousands, comma for decimals) in 3 cells, so `1.234,56` became
`1234.56` and `9,90` became `9.90`. The comma inside "Kabel, 2 m" is text, so
that field is quoted in the output. A lone value like `1.234` with no decimal
comma would be ambiguous (1234 or 1.234), so ask before converting a column
like that.
