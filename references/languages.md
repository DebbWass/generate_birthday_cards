# Writing the cards in the right language

## Choosing the language

In order of priority:

1. The language the user explicitly asked for ("ברכה באנגלית", "make it in Spanish", "בצרפתית בבקשה").
2. The language of the names and details if they clearly belong to one language community.
3. The language the user wrote their request in.

If a request mixes languages ("ברכה לסבתא באנגלית"), the **greeting** goes in the requested
language while you keep talking to the user in their own language. If two cards are asked for in
two different languages, that is fine — each `.card` can carry its own `lang` and `dir`.

Never machine-translate a Hebrew greeting word-for-word into the target language. Write a fresh
greeting the way a person in that language would actually write one on a card: the idioms,
sentence length and level of sentiment differ a lot between languages.

## Direction and page setup

Set `dir` and `lang` on `<html>` for a single-language sheet, or per `<section class="card">`
when the cards differ.

| Script | Languages | `dir` |
|---|---|---|
| Hebrew | he, yi | `rtl` |
| Arabic | ar, fa, ur | `rtl` |
| Latin | en, es, fr, de, it, pt, nl, pl, ro, tr, vi… | `ltr` |
| Cyrillic | ru, uk, bg, sr | `ltr` |
| Greek, Devanagari, CJK, Thai, Amharic… | el, hi, zh, ja, ko, th, am | `ltr` |

The template uses CSS logical properties (`inset-inline-start` / `inset-inline-end`) for the
decorations, so corner placement mirrors automatically when you switch to `rtl`. Use physical
`left` / `right` only when a motif must stay in one fixed corner.

Punctuation in RTL: exclamation marks and commas land correctly on their own as long as `dir` is
set — do not try to "fix" them by reordering characters.

## Fonts

The first family in the stack should be one that genuinely covers the script; leave the system
fallbacks after it so the sheet still renders if there is no network.

| Script | First choice (Google Fonts) | System fallbacks |
|---|---|---|
| Hebrew | `Heebo`, `Rubik`, `Alef` | `Segoe UI`, `Arial`, `David` |
| Latin | `Fredoka`, `Quicksand`, `Baloo 2` | `Segoe UI`, `Calibri`, `Arial` |
| Arabic | `Cairo`, `Tajawal` | `Segoe UI`, `Arial` |
| Cyrillic | `Rubik`, `Nunito` | `Segoe UI`, `Arial` |
| CJK | `Noto Sans SC/JP/KR` | `Microsoft YaHei`, `Yu Gothic`, `Malgun Gothic` |
| Devanagari / Thai / Amharic | `Noto Sans Devanagari` / `Noto Sans Thai` / `Noto Sans Ethiopic` | `Nirmala UI`, `Leelawadee UI`, `Ebrima` |

Scripts with tall ascenders/descenders (Devanagari, Thai, Arabic) need more line height — raise
`.body` `line-height` to about `1.9` for them.

## Grammatical agreement — the thing that most often goes wrong

Many languages inflect for the gender of the person being greeted, and sometimes for the number of
people signing. Getting this wrong is exactly the kind of mistake a recipient notices, so decide the
gender deliberately from the name and the wording of the request, and keep it consistent inside each
card.

- **Hebrew** — verbs, adjectives and "you" all inflect: *שתהיי / שתהיה*, *מאחלת / מאחל*, *יקרה / יקר*.
  Two girls signing together write *מאחלות*.
- **Arabic** — *عيد ميلاد سعيد* is neutral, but wishes inflect: *كل عام وأنتِ بخير* (f) vs *وأنتَ* (m).
- **Russian** — *дорогая / дорогой*, *поздравляем* (from several people) vs *поздравляю*.
- **Spanish / Italian / Portuguese / French** — adjectives agree: *querida/querido*, *cara/caro*.
- **English, Turkish, Finnish, Hungarian, CJK** — no gender agreement; if the recipient's gender is
  unclear, these languages let you stay neutral naturally.

If the gender genuinely cannot be inferred, prefer phrasing that avoids the inflected form rather
than guessing.

## Native greeting openers to draw on

Use these as a starting point, not as a template to fill in — vary the wording between cards.

| Language | Typical opening | Note |
|---|---|---|
| Hebrew | יום הולדת שמח! · מזל טוב! | mention the age naturally: *בת ארבע — איזה יופי!* |
| English | Happy Birthday! · Wishing you a wonderful day! | US/UK cards are short and cheerful |
| Spanish | ¡Feliz cumpleaños! · ¡Que cumplas muchos más! | warmer, more expressive than English |
| French | Joyeux anniversaire ! | note the space before `!` and `?` |
| German | Herzlichen Glückwunsch zum Geburtstag! | children's cards use *Du*, never *Sie* |
| Italian | Tanti auguri di buon compleanno! | |
| Portuguese | Parabéns! Feliz aniversário! | |
| Russian | С днём рождения! | |
| Arabic | كل عام وأنت بخير · عيد ميلاد سعيد | |
| Dutch | Van harte gefeliciteerd! | |
| Polish | Wszystkiego najlepszego z okazji urodzin! | |
| Greek | Χρόνια πολλά! | |
| Turkish | İyi ki doğdun! | literally "good thing you were born" |
| Japanese | お誕生日おめでとう! | |
| Chinese | 生日快乐! | |
| Amharic | መልካም ልደት! | |

## Age and register in other languages

The age-appropriateness rules in SKILL.md are universal, but their expression is not. A greeting for
a 4-year-old in Spanish or Italian can be noticeably more effusive than the Hebrew or English
equivalent without sounding overdone, while German and Dutch children's cards tend to stay plainer.
Match the norm of the language you are writing in rather than transplanting the tone of the request.
