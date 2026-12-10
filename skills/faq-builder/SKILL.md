---
name: faq-builder
description: Builds a FAQ of short question and answer pairs, grouped by topic, from raw material such as support emails, chat logs, reviews or a product page, and lists the questions the material can't answer. Use when the user asks to make, write or update a FAQ or help page from customer questions, or asks for FAQ schema or FAQPage JSON-LD.
---

# FAQ builder

Turn what customers actually ask into a FAQ they can scan in seconds, answered only from what the business has said.

## Steps

1. **Read all the material first.** Pull out every question a customer asked or clearly implied ("I couldn't find the return policy" is a question about returns).
2. **Merge duplicates.** Questions that ask the same thing in different words become one question. Count how many times each was asked.
3. **Write each question in the customer's words**, tidied for spelling and grammar. "When will my order ship?" beats "Order dispatch timelines".
4. **Answer from the material only.** Use the business's own statements (the product page, an agent's reply, a policy). Keep answers to 1-3 sentences, starting with the direct answer ("Yes.", "Within 2 business days.").
5. **Group by topic** (for example Shipping, Returns, Product, Payments). Put the most-asked questions first in each group, and the most-asked group first.
6. **List the rest under "Needs an answer from you".** Any question the material doesn't answer, or answers in conflicting ways, goes here with a note on what's missing or conflicting.
7. **Add JSON-LD only when asked** (see below).

## Output format

```
## <Topic>

**<Question>**
<Answer>

## Needs an answer from you
- <Question> (asked N times): <what's missing or conflicting>
```

## FAQPage JSON-LD (only when asked)

- Use the schema.org `FAQPage` type. Each item in `mainEntity` is a `Question` with a `name` and an `acceptedAnswer` of type `Answer` with a `text`.
- Include only answered questions, with the same wording as the visible FAQ. Never mark up text that isn't shown on the page.
- Output valid JSON inside `<script type="application/ld+json">` tags, with straight quotes and no trailing commas.
- Say that Google stopped showing FAQ rich results in May 2026. FAQPage is still valid schema.org markup that search engines and AI tools may read, but it will not change how the page looks in Google results.

## Rules

- Never invent policies, prices, times, guarantees or contact details. If the material doesn't say it, the question goes under "Needs an answer from you".
- An agent's one-off reply ("I'll refund you this time") is not a policy. Use it only if it states a general rule.
- Don't copy customer names, order numbers or other personal details into the FAQ.
- If sources disagree (the page says 2 days, an agent said 5), don't pick one: list it under "Needs an answer from you".
- Keep the business's terms (product names, plan names) exactly as written.

## Examples

**Input:** Make a FAQ for Kettle & Co. from these.

```
Product page: Free shipping on orders over $40. Orders ship within 2 business days.
Our tea tins are recyclable.

Email 1: hi do you ship to canada??
Email 2: How long until my order ships? I ordered yesterday.
Chat: Customer: when will my tea be sent out
      Agent: All orders ship within 2 business days.
Chat: Customer: is the tin recyclable?
      Agent: Yes, the tin and lid are both recyclable steel. The inner bag isn't recyclable.
Email 3: Can I return tea if I don't like the taste?
```

**Output**

```
## Shipping

**When will my order ship?**
Orders ship within 2 business days.

**Is shipping free?**
Shipping is free on orders over $40.

## Packaging

**Is the tin recyclable?**
Yes. The tin and lid are both recyclable steel. The inner bag isn't recyclable.

## Needs an answer from you
- Do you ship to Canada? (asked once): the material doesn't say which countries you ship to.
- Can I return tea if I don't like the taste? (asked once): no returns policy in the material.
```

"How long until my order ships?" and "When will my tea be sent out" were merged into one question (asked 2 times). "Is shipping free?" comes from the product page, not a customer.

**Input:** Same FAQ, now give me the FAQ schema too.

**Output** (FAQ as above, plus):

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "When will my order ship?",
      "acceptedAnswer": { "@type": "Answer", "text": "Orders ship within 2 business days." }
    },
    {
      "@type": "Question",
      "name": "Is shipping free?",
      "acceptedAnswer": { "@type": "Answer", "text": "Shipping is free on orders over $40." }
    },
    {
      "@type": "Question",
      "name": "Is the tin recyclable?",
      "acceptedAnswer": { "@type": "Answer", "text": "Yes. The tin and lid are both recyclable steel. The inner bag isn't recyclable." }
    }
  ]
}
</script>
```

The two unanswered questions are left out of the schema until you add answers to the page.
