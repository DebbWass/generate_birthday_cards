---
name: generate-birthday-cards
description: Turn a one-line request into printable, individually designed greeting cards as an A4 PDF — birthday cards above all, and equally holiday, thank-you, get-well, new-baby, teacher-farewell or congratulation cards. Writes each greeting in whatever language is asked for (Hebrew, English, Arabic, Russian, Spanish, French and others), with correct direction, fonts and gender agreement, and infers age, tone and closeness from context instead of interrogating the user. Use this whenever someone wants a greeting or card written and laid out to print — "ברכה ליום הולדת", "2 ברכות לשירה בת 4", "כרטיס ברכה להדפסה", "make a birthday card for my niece", "print two cards from Dana and Yaeli" — including when they only say "write a birthday greeting" without mentioning printing, since a ready-to-print card is what they actually want.
---

# Printable greeting cards

The user should be able to write one plain sentence and get back a finished PDF. Everything else —
the wording, the palette, the layout, the number of cards — you infer. Asking a string of setup
questions defeats the point of the skill; a sensible decision made silently is almost always better
than a question, and the user can correct any of it afterwards in one message.

## 1. Read the request

Extract whatever is present, and infer the rest:

- who the card is for (name, age, gender)
- the occasion — birthday unless something else is stated
- who is signing, and how many cards that implies
- the relationship and how close it is
- the **language** for the greeting
- any design or print wishes

Example: *"2 ברכות לשירה בת 4, ממאיה ומרוני. הן חברות מהצהרון, לא חברות הכי טובות."* → two cards,
Hebrew, a 4-year-old girl named Shira, signed separately by Maya and Roni, friendly-but-not-intimate
warmth, one A4 sheet with two cards.

**Defaults when nothing is said:** birthday; age-appropriate wording; the language of the request;
warm, happy, unfussy tone; childlike but not babyish design; soft cheerful colours; light birthday
illustrations; cards visibly different from one another; A4; PDF; one card per person signing.

Ask a question only when a detail is genuinely unrecoverable *and* changes the greeting materially —
most often the recipient's gender in a gendered language when the name does not settle it. Even
then, prefer wording that sidesteps the inflection over stopping to ask.

## 2. Choose the language and write the greetings

The greeting goes in the language the user asked for; if they asked for a language other than their
own, keep talking to them in theirs. Read `references/languages.md` before writing whenever the
greeting is not in the language of the request, or the language is gendered, or it is written in a
non-Latin script — it covers direction, font stacks, grammatical agreement and native card idiom.
Write natively in the target language rather than translating a Hebrew or English draft.

**Match warmth to the actual relationship.** This is the difference between a card that lands and
one that feels off. For an ordinary friendship — kids from the same after-school programme, a
classmate, a colleague — write warmly but not intimately: no "you're my best friend in the whole
world", no declarations of devotion. Simple, age-appropriate wishes read as sincere. Save personal
and emotionally direct language for relationships the user describes as close.

**Match the wording to the age.** For a 3–6 year old: short lines, concrete pleasures — cake,
balloons, games, friends. For 7–12: a little more personality, a nod to what they like. Teenagers
and adults: drop the sing-song, keep it genuine and brief. Never write a greeting a child would
need help understanding.

**When there are several cards, write several greetings.** Swapping the signature on one text is
the single most obvious failure of this skill. Give each card its own angle — one wishes a fun day,
another a good year, another mentions something they share — its own opening, and its own rhythm.
Each has to stand on its own, because they are cut apart and handed over separately.

Keep the body to roughly 2–4 short lines. A printed card is read in a glance; long paragraphs look
like a letter and overflow the layout.

## 3. Build the sheet

Copy `assets/card_template.html` into the working folder and edit it. It is a complete A4 sheet:
`@page` at A4 with a 10 mm safe margin, `body.layout-N` grids for 1–6 cards per page, per-card
palette variables, a decoration layer, and centred text. Set `dir`/`lang` and the font stack for the
language, pick `layout-N` for the card count, then fill in each `<section class="card">`.

Read `references/design.md` for the palettes, the ready-made SVG motifs (balloons, cake, confetti,
stars, gift, bunting, hearts), layout sizes, and print-safety rules. Give each card a different
palette and different motifs — visual variety carries as much of "these are different cards" as the
text does. Two motifs per card, in corners, with the middle left open: white space is what makes a
card look designed rather than crowded.

Put the file in the user's working directory (or their stated output folder), named for the
occasion — e.g. `cards_shira.html` alongside `cards_shira.pdf`.

## 4. Render the PDF

```bash
python scripts/html_to_pdf.py cards_shira.html cards_shira.pdf
```

The script drives headless Chrome or Edge, prints A4 with backgrounds and no browser header or
footer, and needs no packages installed. If it reports that no browser was found, set `CHROME_PATH`
to the executable and rerun. Add `--wait=8000` if web fonts need longer to load.

## 5. Check before handing it over

Open the HTML in a browser preview if you have one and look at the rendered sheet — most layout
problems are obvious at a glance and invisible in the source. Confirm:

- names spelled exactly as the user wrote them, in every card
- the number of cards matches the number requested or implied
- the greeting is in the right language, right direction, with agreement correct throughout
- no text touches or crosses a card edge, and nothing is clipped
- the cards genuinely differ — text and design both
- the PDF exists and has the expected page count

If text overflows, shorten the greeting before shrinking the font: a card that is hard to read is
worse than one that says less.

## 6. Hand it over

Give the user the PDF (send the file if you can, otherwise its path), one line on what is on the
sheet — how many cards, which language, who signs each — and offer a change rather than a
questionnaire: a different palette, a warmer or cooler tone, another language, more cards.

## Beyond birthdays

The same pipeline handles any short printed greeting: holiday cards, thank-you notes, get-well
wishes, new-baby congratulations, end-of-year cards for a teacher, invitations. Swap the motifs for
ones that fit the occasion and keep everything else — the tone matching, the per-card variety, the
A4 layout, the safe margins.
