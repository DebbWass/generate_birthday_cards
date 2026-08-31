# generate-birthday-cards

A [Claude Code](https://claude.com/claude-code) skill that turns one plain sentence into printable,
individually designed greeting cards — delivered as a print-ready A4 PDF.

> *"2 ברכות לשירה בת 4, ממאיה ומרוני. הן חברות מהצהרון, לא חברות הכי טובות."*

…produces one A4 sheet with two cards that differ in wording **and** in design, in Hebrew, pitched
at a 4-year-old, warm but not intimate — with no follow-up questions.

## What it does

- **Infers instead of interrogating** — recipient, age, occasion, who is signing, how many cards,
  and how close the relationship is, all read from the request.
- **Writes in the language you ask for** — Hebrew, English, Arabic, Russian, Spanish, French and
  more, with correct text direction, font stacks per script, and grammatical gender agreement
  (*שתהיי/שתהיה*, *querida/querido*, *дорогая/дорогой*). Greetings are written natively, not
  translated.
- **Matches tone to the actual relationship** — a kid from the after-school programme does not get
  "you're my best friend in the whole world".
- **Makes each card different** — its own palette, motifs, opening and rhythm. Never the same text
  with the signature swapped.
- **Outputs a real print file** — A4, safe margins, cut guides, backgrounds that actually print.

Birthdays are the default, but the same pipeline handles holiday cards, thank-you notes, get-well
wishes, new-baby congratulations and teacher farewells.

## Install

Clone anywhere, then link it into your personal skills directory:

```bash
git clone https://github.com/DebbWass/generate_birthday_cards.git
```

**macOS / Linux**

```bash
ln -s "$(pwd)/generate_birthday_cards" ~/.claude/skills/generate-birthday-cards
```

**Windows** (a junction avoids needing administrator rights)

```bash
cmd /c mklink /J "%USERPROFILE%\.claude\skills\generate-birthday-cards" "C:\path\to\generate_birthday_cards"
```

The skill loads at the start of the next session.

## Requirements

- **Chrome, Chromium or Edge** — the PDF is produced by headless Chrome. Set `CHROME_PATH` if it
  lives somewhere unusual.
- **Python 3** — for the renderer script. No third-party packages.

Web fonts are fetched from Google Fonts when there is a connection, and fall back to system fonts
when there isn't.

## Usage

Just describe what you want:

```
ברכת יום הולדת לילדה בת 5 מדנה ומיעלי, שתי חברות מהגן
4 thank-you cards in English for our teacher, from the whole class
ברכה לסבתא בת 80 בערבית, מכל הנכדים
```

You get two files in your working directory: `cards_<name>.html` (editable source) and
`cards_<name>.pdf` (the print file). Print at 100% — not "fit to page" — and cut along the dashed
guides.

Follow-ups work the same way: *"make the second greeting a bit warmer"*, *"swap card 1 to blue"*,
*"same cards in English too"*.

## Layout

```
SKILL.md                    the skill: workflow, tone rules, defaults
scripts/html_to_pdf.py      HTML → A4 PDF via headless Chrome/Edge, no dependencies
assets/card_template.html   A4 sheet template — 1/2/3/4/6-card grids, safe margins, cut guides
references/languages.md     direction, fonts, gender agreement, native greeting idiom per language
references/design.md        palettes, SVG motif library, layout sizes, print-safety rules
```

`generate_birthday_cards_SKILL.md` is the original plain-language specification the skill was
built from, kept for reference.
