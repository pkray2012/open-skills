---
name: pii-redactor
description: Removes or masks personal data (names, emails, phone numbers, street addresses, ID, account and card numbers, dates of birth, IP addresses) in text, logs or CSV files, using consistent placeholders and a short report of what was replaced. Use when the user asks to redact, anonymise, mask, scrub or remove personal data or PII before sharing text, pasting logs into a ticket, or sending data to another tool.
---

# PII redactor

Make text safe to share while keeping it useful: the same person stays the same placeholder, so the story in a log or a table still makes sense.

This is a best-effort aid, not a compliance guarantee. Always tell the user to check the output before sharing it.

## Steps

1. **Ask what it's for, if unclear.** Who will see it, and whether anything must stay (for example, city or country for a bug about regions). Default to redacting everything in the list below.
2. **If you can run code and the input is large** (more than a screen or two, or any file), do the work in code: regular expressions for emails, phone numbers, IPs and card numbers (check card candidates with the Luhn check), then read through the result for names, addresses and free-text notes that patterns miss. Never paste a large file back by hand.
3. **Find and replace each item with a typed placeholder:**

| Type | Placeholder | Covers |
|---|---|---|
| Person's name | `[NAME_1]` | Full names, and first or last names of the same person |
| Email | `[EMAIL_1]` | Any email address |
| Phone | `[PHONE_1]` | Any phone number, any format |
| Street address | `[ADDRESS_1]` | House number, street, flat, postcode |
| ID number | `[ID_1]` | Customer or user IDs, account numbers, government IDs, passport numbers |
| Card number | `[CARD_1]` | Payment card numbers, whole number |
| Date of birth | `[DOB_1]` | Birth dates only, not other dates |
| IP address | `[IP_1]` | IPv4 and IPv6 addresses |

4. **Keep placeholders consistent.** Number each type in order of first appearance. The same value always gets the same placeholder, even in a different format (`Priya.Nair@Example.com` and `priya.nair@example.com` are one email; `+1 202-555-0143` and `(202) 555-0143` are one phone). If "Priya Nair" is `[NAME_1]`, a later "Priya" is `[NAME_1]` too.
5. **Output the redacted text** in the same format as the input (same CSV columns and order, same log lines).
6. **Add the report:** counts by type, the number of distinct values per type, what you deliberately kept, and anything you weren't sure about.

## Rules

- The report never contains original values. Don't write "replaced priya.nair@example.com", only "EMAIL: 3 (2 distinct)".
- Don't output a mapping of placeholders to real values unless the user asks. If they do, give it separately and warn them not to share it with the redacted text.
- Keep what isn't personal: timestamps, log levels, product names, error codes, amounts, company names, and cities or countries on their own. Say what you kept, and warn when kept fields could still identify someone in a small dataset.
- Card numbers are replaced whole. Don't keep the last 4 digits unless the user asks.
- If you're not sure whether something is personal (a word that might be a name, a long number that might be an ID), redact it and list it under "Please check".
- Scan free-text fields (notes, comments, message bodies) in CSVs and logs, not just the obvious columns.
- Never claim the output is anonymous or compliant with any law (GDPR, HIPAA, DPDP). Redaction can miss things, and combinations of kept fields can still identify people.

## Examples

**Input:** Redact this before I paste it into a support ticket. (All data is invented; the card is a standard test number.)

```
2026-11-02 09:14:07 INFO login ok user=priya.nair@example.com ip=203.0.113.24
2026-11-02 09:15:30 WARN payment failed for Priya Nair, card 4111 1111 1111 1111, phone +1 202-555-0143
2026-11-02 09:20:11 INFO password reset requested by priya.nair@example.com ip=203.0.113.24
2026-11-02 09:21:45 INFO login ok user=rahul.das@example.com ip=198.51.100.7
```

**Output**

```
2026-11-02 09:14:07 INFO login ok user=[EMAIL_1] ip=[IP_1]
2026-11-02 09:15:30 WARN payment failed for [NAME_1], card [CARD_1], phone [PHONE_1]
2026-11-02 09:20:11 INFO password reset requested by [EMAIL_1] ip=[IP_1]
2026-11-02 09:21:45 INFO login ok user=[EMAIL_2] ip=[IP_2]
```

Report: 9 values replaced. EMAIL: 3 (2 distinct). IP: 3 (2 distinct). NAME: 1. CARD: 1. PHONE: 1. Kept: timestamps, log levels and messages. Please check the output before sharing; this is a best-effort redaction.

**Input:** Mask the personal data in this CSV so I can send it to an analytics tool.

```
customer_id,name,email,city,dob,plan
C-1042,Anita Verma,anita.v@example.com,Pune,1988-07-19,Pro
C-1043,Tomas Brennan,tomas.brennan@example.com,Leeds,1991-02-03,Basic
C-1042,Anita Verma,anita.v@example.com,Pune,1988-07-19,Pro
```

**Output**

```
customer_id,name,email,city,dob,plan
[ID_1],[NAME_1],[EMAIL_1],Pune,[DOB_1],Pro
[ID_2],[NAME_2],[EMAIL_2],Leeds,[DOB_2],Basic
[ID_1],[NAME_1],[EMAIL_1],Pune,[DOB_1],Pro
```

Report: 12 values replaced in 3 rows. ID: 3 (2 distinct). NAME: 3 (2 distinct). EMAIL: 3 (2 distinct). DOB: 3 (2 distinct). Kept: city and plan, which are not personal on their own, but in a small dataset city plus plan could still point to one person. Rows and column order are unchanged. Please check the output before sharing; this is a best-effort redaction.
