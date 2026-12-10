---
name: presentation-outliner
description: Turns a topic, document or rough notes into a slide-by-slide outline for a talk, pitch or update, with a one-line takeaway, a message-style title per slide, supporting points, suggested visuals and optional speaker notes. Use when the user asks to outline a presentation, plan a deck or slides, structure a talk or pitch, or turn a report or notes into slides.
---

# Presentation outliner

Plan a deck where every slide makes one point and the titles alone tell the story.

## Steps

1. **Get the basics:** who the audience is, what you want them to do or decide, how long the talk is, and the source material. If the length or audience is missing, ask, or assume and say what you assumed.
2. **Write the takeaway:** one sentence the audience should remember. Every slide must support it.
3. **Size the deck:** start from roughly one slide per minute of talking time, and say you used that rule. Use fewer slides for story-heavy or discussion-heavy talks and more for fast, visual ones.
4. **Pick a simple structure** that fits the goal, for example:
   - Pitch: problem, solution, evidence, business model, team, ask.
   - Update or proposal: headline result, what happened, why, what we recommend, what we need.
   - Teaching: why it matters, the idea, a worked example, common mistakes, summary.
5. **Outline each slide:**
   - **Title as a full message**, a sentence with the point in it: "Revenue grew 40% after the price change", not "Revenue".
   - **2-4 supporting points**, short phrases rather than paragraphs.
   - **Suggested visual**, specific enough to build: "line chart of monthly subscribers, Feb-Jun, March marked", not "a chart".
   - **Speaker notes** only if the user asks: a few conversational sentences per slide. People speak about 120-150 words a minute, so keep notes in line with the slide's time.
6. **Check the outline:** read the titles alone, in order. They should tell the whole story. Move anything that doesn't support the takeaway to an appendix.

## Rules

- Never invent data, quotes, customers or results. Every number must come from the user's material.
- Where a number or fact is needed but missing, put a clear placeholder such as `[add Q3 figure]` and list the placeholders at the end.
- Show your arithmetic in a note when you work out a figure (a percentage change, a total), so the user can check it.
- One message per slide. If a slide needs two titles, split it.
- A pitch or proposal ends with a clear ask: the decision, money or help you want.
- Output an outline, not finished slides, unless the user asks for more.

## Examples

**Input:** "5-minute update to our leadership team, speaker notes please. Tidewater Coffee subscription: we raised the price from ₹499 to ₹549 a month in March. Subscribers: 1,200 in Feb, 1,150 in March, 1,310 in June. Exit survey of 60 people who cancelled: 38 said delivery delays, 14 said price, 8 other. I want to keep the new price and test an annual plan."

**Output**

**Takeaway:** Monthly revenue is up about 20% since the ₹549 price rise and subscribers are above where they started, so we should keep the price and test an annual plan.

5 minutes, so 5 slides (about one per minute).

**1. Monthly revenue is up about 20% since the price rise**
- ₹499 to ₹549 a month from March
- Monthly revenue: about ₹5.99 lakh in Feb, about ₹7.19 lakh in June
- About half the gain is the higher price, the rest is more subscribers
- We recommend keeping the price and testing an annual plan
- Visual: two large numbers, Feb vs June revenue, with an arrow
- Notes: "The short version: revenue is up about a fifth since the price rise. About half of that is the price itself and half is more subscribers. The rest of this update is why, and what we want to do next."

**2. Subscribers dipped 4% in March, then recovered to 1,310 by June**
- 1,200 in Feb, 1,150 in March, 1,310 in June
- June is 110 above where we started
- Visual: line chart of subscribers, Feb-Jun, price change marked [add April and May counts]
- Notes: "We lost 50 people in the first month. By June we were well past our starting point."

**3. Delivery delays, not price, drove most cancellations**
- 38 of 60 cancellers (63%) named delivery delays
- 14 of 60 (23%) named price, 8 named other reasons
- Visual: horizontal bar chart of cancellation reasons
- Notes: "Late deliveries cost us almost three times as many customers as the price did."

**4. An annual plan could lock in subscribers for longer**
- Offer a yearly price of [add proposed annual price]
- Test with [add test group size] new subscribers from [add start month]
- Measure uptake and cancellations after [add review period]
- Visual: simple timeline of the test
- Notes: "We'd like to test this small before rolling it out."

**5. We need two decisions today: keep ₹549, and approve the annual-plan test**
- Keep the monthly price at ₹549
- Approve the test and its budget [add budget]
- Visual: the two decisions as a checklist
- Notes: "If we can agree both today, the test can start in [add start month]."

Arithmetic: Feb revenue 1,200 x ₹499 = ₹5,98,800; June revenue 1,310 x ₹549 = ₹7,19,190; change = 20.1%. Price alone (1,200 x ₹549 = ₹6,58,800) is +10.0%; the rest comes from the extra subscribers. March dip: 50 / 1,200 = 4.2%. This assumes every subscriber pays the monthly price; adjust if some are on discounts.

Placeholders: April and May subscriber counts, proposed annual price, test group size, start month, review period, budget.
