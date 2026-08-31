# Visual design: palettes, motifs, layout

Read this while building the sheet. Everything here is raw material to combine, not a fixed recipe —
two cards produced from the same palette and the same motif in the same arrangement will look like a
duplicate even when the words differ.

## Palettes

Each palette gives `--bg` (card background), `--ink` (body text), `--accent` (title), `--accent2`
(signature and ornament). They are all light enough to keep printed text readable and cheap enough
in ink for a home printer.

| Name | `--bg` | `--ink` | `--accent` | `--accent2` | Feels like |
|---|---|---|---|---|---|
| Peach party | `#fff7f2` | `#4a3f44` | `#e8746b` | `#6f9e8f` | warm, classic birthday |
| Mint garden | `#f4f9f7` | `#3d4a46` | `#5f9ea0` | `#e0a37a` | fresh, calm |
| Lilac confetti | `#f9f6fd` | `#453f52` | `#8a76bd` | `#e8a0b8` | playful, soft |
| Sunny lemon | `#fffbef` | `#4a463a` | `#e8a33d` | `#7aa8c9` | bright, cheerful |
| Sky balloons | `#f3f8fd` | `#3b4652` | `#4f8fc0` | `#f0a07a` | airy, works for any gender |
| Berry cream | `#fdf5f7` | `#4c3d43` | `#c96b8a` | `#8fae8b` | sweet, a little festive |

Supporting fill colours for the motifs: `#f7b7ae` `#ffd9a0` `#a8cfc4` `#cdb8e6` `#ffcf5c` `#f7d1a0`
`#c9b8a8`. Keep decoration fills lighter than the title colour so the eye lands on the words first.

## Motif snippets

Drop these inside `<div class="deco">` and position each with an inline `style` such as
`style="top:7mm; inset-inline-start:8mm;"`. Two motifs per card is usually right; three is the
ceiling. Corners and edges only — nothing behind the text block.

**Balloons**
```html
<svg width="112" height="120" viewBox="0 0 112 120" fill="none">
  <ellipse cx="30" cy="32" rx="20" ry="25" fill="#f7b7ae"/>
  <ellipse cx="70" cy="24" rx="16" ry="20" fill="#ffd9a0"/>
  <path d="M30 57c4 12-6 20-2 34" stroke="#c9b8a8" stroke-width="1.6" fill="none"/>
  <path d="M70 44c-3 12 5 20 1 32" stroke="#c9b8a8" stroke-width="1.6" fill="none"/>
</svg>
```

**Cake with candles**
```html
<svg width="110" height="96" viewBox="0 0 110 96" fill="none">
  <rect x="26" y="46" width="60" height="30" rx="6" fill="#ffe3c9"/>
  <rect x="26" y="46" width="60" height="10" rx="5" fill="#f7b7ae"/>
  <rect x="46" y="28" width="3" height="16" rx="1.5" fill="#a8cfc4"/>
  <rect x="63" y="28" width="3" height="16" rx="1.5" fill="#cdb8e6"/>
  <circle cx="47.5" cy="25" r="3.4" fill="#ffcf5c"/>
  <circle cx="64.5" cy="25" r="3.4" fill="#ffcf5c"/>
</svg>
```

**Confetti scatter**
```html
<svg width="110" height="80" viewBox="0 0 110 80" fill="none">
  <circle cx="16" cy="60" r="4" fill="#f7b7ae"/>
  <circle cx="46" cy="70" r="3" fill="#a8cfc4"/>
  <circle cx="86" cy="52" r="4.5" fill="#ffd9a0"/>
  <rect x="62" y="64" width="7" height="7" rx="1.5" fill="#cdb8e6" transform="rotate(20 62 64)"/>
</svg>
```

**Star**
```html
<svg width="60" height="60" viewBox="0 0 60 60" fill="none">
  <path d="M30 8l6.2 12.6L50 22.6l-10 9.7 2.4 13.8L30 39.6 17.6 46l2.4-13.8-10-9.7 13.8-2z" fill="#ffd9a0"/>
</svg>
```

**Gift box**
```html
<svg width="90" height="90" viewBox="0 0 90 90" fill="none">
  <rect x="18" y="38" width="54" height="40" rx="4" fill="#a8cfc4"/>
  <rect x="18" y="38" width="54" height="10" rx="3" fill="#8fbdb1"/>
  <rect x="41" y="38" width="8" height="40" fill="#fff3e2"/>
  <path d="M45 38c-8-2-14-6-12-11 2-4 9-1 12 11 3-12 10-15 12-11 2 5-4 9-12 11z" fill="#fff3e2"/>
</svg>
```

**Ribbon / bunting**
```html
<svg width="150" height="52" viewBox="0 0 150 52" fill="none">
  <path d="M4 8c40 22 102 22 142 0" stroke="#c9b8a8" stroke-width="1.6" fill="none"/>
  <path d="M24 15l12 2-5 12z" fill="#f7b7ae"/>
  <path d="M56 21l12 1-5 12z" fill="#ffd9a0"/>
  <path d="M88 21l12-1-7 12z" fill="#a8cfc4"/>
  <path d="M118 15l12-3-6 13z" fill="#cdb8e6"/>
</svg>
```

**Soft hearts**
```html
<svg width="80" height="70" viewBox="0 0 80 70" fill="none">
  <path d="M26 46c-10-7-18-13-18-21a9 9 0 0117-4 9 9 0 0117 4c0 8-8 14-18 21z" fill="#f7b7ae"/>
  <path d="M58 58c-6-4-11-8-11-13a5.5 5.5 0 0110.4-2.4A5.5 5.5 0 0169 45c0 5-5 9-11 13z" fill="#e8b7c6"/>
</svg>
```

## Making cards on one sheet feel different from each other

Change at least three of these between cards, so that a difference in wording is reinforced visually:

- the palette
- which motifs appear, and in which corners
- the title wording (`יום הולדת שמח, שירה!` vs `מזל טוב, שירה!` vs `לשירה היקרה`)
- the ornament between body and signature — swap `.rule` for a small inline SVG, or drop it
- title size, or whether the greeting is three short lines or two longer ones

What should *not* vary: the safe margin, the card border, and readability. A sheet where one card is
noticeably harder to read than the others looks like a mistake rather than a choice.

## Layout on the sheet

`body.layout-N` picks the grid. Choose N from the number of cards:

| Cards | Class | Card size (approx.) |
|---|---|---|
| 1 | `layout-1` | 190 × 277 mm |
| 2 | `layout-2` | 190 × 135 mm — the default, generous and easy to cut |
| 3 | `layout-3` | 190 × 89 mm |
| 4 | `layout-4` | 92 × 135 mm |
| 5–6 | `layout-6` | 92 × 89 mm |

More than six cards on a page stops being pleasant to read or to cut — put them on additional
sheets instead by adding another `<div class="sheet">` (each sheet becomes its own PDF page).

For an odd number in a two-column layout, leave the last cell empty rather than stretching a card:
add `<section class="card" style="border:none; background:none;"></section>` as a spacer.

## Print safety

- The 10 mm `.sheet` padding is the safe margin. Consumer printers clip beyond it.
- Text never goes closer than ~10 mm to a card edge — that is what the card's own padding is for.
- Keep body text at 10.5 pt or larger; below that it prints muddy.
- Backgrounds print because of `print-color-adjust: exact` — do not remove it.
- The dashed card border is the cut guide. Keep it light grey (`#c9c9c9`) so it disappears after
  cutting rather than framing the card in a hard line.
