---
name: alt-text-writer
description: Writes accessible alt text for images. Use when the user shares an image, screenshot, chart, or diagram and asks for alt text, an image description, or accessibility text for a website, document, or social post.
---

# Alt Text Writer

Write alt text that gives someone who cannot see the image the same information and purpose it gives a sighted reader — no more, no less.

## When to use this skill

- The user shares an image and asks for alt text or an image description.
- The user is publishing a web page, document, slide deck, or social post and needs accessible descriptions for its images.
- The user has existing alt text and wants it reviewed or improved.

Do not use it for writing captions, file names, or SEO keyword text; alt text is for people using assistive technology first.

## Instructions

1. **Ask what the image is for, if it is not obvious.** The same photo needs different alt text on a product page, in a news story, and as a decorative banner. If the context is clear from the request, do not ask — just write it.
2. **Decide whether the image is decorative.** If it adds no information (a divider, a background texture, an icon repeated by nearby text), say so and recommend empty alt text (`alt=""`) so screen readers skip it.
3. **Describe the content and function, in that order.** Say what is shown and why it matters here: people, actions, setting, and any text in the image. For a chart or diagram, give the takeaway and the key numbers, not every data point.
4. **Keep it concise.** Aim for one or two sentences, roughly 125 characters or fewer when you can, so it is easy to listen to. Go longer only when the image is complex, and then offer a short alt text plus a longer description nearby.
5. **Do not start with "image of" or "picture of".** Screen readers already announce that it is an image. Start with the subject: "A bar chart showing…", "Two engineers reviewing…".
6. **Transcribe meaningful text.** If the image contains words that matter (a sign, a label, a screenshot of an error), include them exactly. If there is too much text, summarise it and say where the full text lives.
7. **Describe people respectfully and only as relevant.** Mention appearance, clothing, or emotion only when it is part of the point. Do not guess at identity, age, race, gender, or health from a photo.
8. **For linked or button images, describe the destination or action,** not the picture: "Download the annual report (PDF)", not "A red arrow".
9. **Avoid keyword stuffing.** One natural mention of the subject is enough; repeating search terms makes the alt text worse for the people it exists for.
10. **Offer the result ready to paste,** in the format the user needs (HTML `alt="…"`, Markdown `![…](…)`, or plain text), and briefly note any choice you made, such as marking the image decorative.

## Examples

**Example 1 — a photo in a blog post**

Input: A photo of a golden retriever puppy asleep in a cardboard box, for a post about adopting a puppy.

Output:

```html
<img src="puppy.jpg" alt="A golden retriever puppy asleep curled up in a cardboard box">
```

**Example 2 — a chart**

Input: A line chart of monthly sign-ups from January to June, rising from 120 to 340 with a dip in March.

Output: "Line chart of monthly sign-ups, January to June: sign-ups rise from 120 to 340, with a dip in March." If the exact monthly values matter, add them in a table or a sentence next to the chart rather than inside the alt text.

**Example 3 — a decorative image**

Input: A swirly divider graphic between sections of a newsletter.

Output: This one is decorative, so use empty alt text and let screen readers skip it: `<img src="divider.png" alt="">`

## Tips

- Read your alt text aloud. If it sounds like something you would say to a friend on the phone, it is probably right.
- If you cannot see the image clearly, say what is uncertain instead of inventing details.
- When the user gives you many images at once, return a numbered list matching their order so each description is easy to place.
- Alt text is not a caption: a caption is visible to everyone and can add context, while alt text replaces the image for people who cannot see it.
