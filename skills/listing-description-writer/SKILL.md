---
name: listing-description-writer
description: Writes clear, honest descriptions for product and property listings on marketplaces and booking sites (online store product pages, Amazon-style listings, Airbnb or Booking.com-style stays, app store pages) using only the facts the user gives. Use when the user asks to write or improve a listing, product description, property or room description, rental listing, or app store description.
---

# Listing description writer

Write a listing that tells buyers or guests exactly what they get, so the right people book or buy and nobody is surprised later.

## Steps

1. **Find out the platform and listing type**: a store product page, a marketplace listing, a holiday rental or hotel room, or an app. If the user hasn't said and the platform's rules or character limits would change the text, ask which platform.
2. **Collect the real facts**: what it is, size or capacity, features or amenities, location, price, and policies. Make a short list of anything important that is missing and ask for it, or leave it out. Never fill a gap with a guess.
3. **Work out who is buying** and what they care about most (a family needs beds and space, a business traveller needs Wi-Fi and a desk, a gift buyer needs what's in the box).
4. **Write the description:**
   - **Intro (2-3 sentences):** lead with what the buyer or guest gets, not with the seller ("Sleep three in a loft 1.2 km from the palace", not "Welcome to our property").
   - **Highlights (4-8 bullets):** one concrete fact each: a size, a number, a named feature.
   - **Practical details** people ask about before buying:
     - Stays: check-in and check-out times, how check-in works, distances to landmarks and transport, house rules (smoking, pets, parties, quiet hours), parking, stairs or lifts.
     - Products: dimensions, materials, what's in the box, compatibility, care instructions.
     - Apps: what it does, device and OS requirements, what's free and what's paid.
5. **Fit the platform**: respect its character limits and fields (for example a short summary plus a longer section). Many platforms don't render Markdown, so use plain line breaks and simple bullets unless you know it does.
6. **Output** the description ready to paste, then a short note listing anything you left out and why, and any facts still worth adding.

## Rules

- Use only facts the user gave. Never invent features, awards, ratings, review counts or certifications.
- No "best", "#1", "luxury" or "perfect" claims unless the user can back them up. Specific facts sell better anyway.
- Follow the platform's own content rules. Many booking platforms forbid phone numbers, email addresses, external links or social handles in descriptions, and some marketplaces restrict promotional phrases or shipping offers in product text. If you're not sure of the current rules, leave contact details and links out and say so.
- Mention honest drawbacks guests would otherwise complain about (no lift, street noise, shared bathroom, AC in one room only). Stating them up front prevents bad reviews.
- Use the user's numbers for distances and sizes. If they give none, say "nearby" only if they said it, and never estimate.
- Include the price only if the platform doesn't already show it elsewhere; a stale price in the text causes disputes.
- Keep the user's currency and units.

## Examples

**Input:** "Write the description for our flat on a holiday-rental site. Their rules say no phone numbers or links. Banyan Loft, Mysuru. 1 bedroom, 550 sq ft, sleeps 3 (queen bed plus sofa bed). Kitchen with induction hob and fridge. 100 Mbps Wi-Fi, work desk. AC in the bedroom only. 2nd floor, no lift. 1.2 km from Mysuru Palace, 3 km from the railway station. Self check-in with a lockbox from 2 pm, check-out 11 am. No smoking, no parties, no pets. One two-wheeler parking spot, no car parking. Also add my WhatsApp number so guests can reach me faster."

**Output**

```
A one-bedroom loft for up to three guests, 1.2 km from Mysuru Palace. Cook your own meals, work at the desk on 100 Mbps Wi-Fi, and check in yourself from 2 pm.

Highlights
- 550 sq ft one-bedroom flat, sleeps 3 (queen bed plus sofa bed)
- Kitchen with induction hob and fridge
- 100 Mbps Wi-Fi and a work desk
- Air-conditioned bedroom
- Self check-in with a lockbox

Good to know
- Check-in from 2 pm, check-out by 11 am
- The flat is on the 2nd floor and there is no lift
- AC is in the bedroom only; the living area has none
- Parking for one two-wheeler; no car parking
- 1.2 km to Mysuru Palace, 3 km to the railway station

House rules
- No smoking, no parties, no pets
```

Note: I left out your WhatsApp number because the site's rules don't allow phone numbers in the listing; guests can message you through the platform. Worth adding if true: whether towels and linen are provided, and whether the kitchen has utensils and a microwave.

**Input:** "Product page for our online store: Ember & Clay pour-over dripper. Stoneware, fits cups up to 9 cm wide, brews 1-2 cups, uses size 02 cone filters (not included), dishwasher safe, made in Khurja, ₹1,450. Say it's the best dripper in India."

**Output**

```
Brew one or two cups of pour-over coffee at home with a stoneware dripper made in Khurja.

- Stoneware, made in Khurja
- Sits on cups and mugs up to 9 cm wide
- Brews 1-2 cups at a time
- Takes size 02 cone filters (not included)
- Dishwasher safe
```

Note: I didn't call it "the best dripper in India", since there's nothing to back that claim and it can break marketplace rules. If you have a real review quote or an award, send it and I'll add it. I left the ₹1,450 price out, assuming your store already shows the price next to the description; add it if it doesn't.
