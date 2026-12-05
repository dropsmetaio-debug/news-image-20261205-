[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/dropsmetaio-debug/news-image-20261205-/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/dropsmetaio-debug/news-image-20261205-/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# The World in One Page — Saturday, 5 December 2026

Entry for the make.fun bounty **"Sum up 5 December's world news in one
image"** (`news-image-20261205`).

The entry is a single front-page-style poster (1024×1024 PNG) that sums
up the world news of Saturday, 5 December 2026 so a reader who missed
the day can tell what happened from the image alone.

## The stories on the page

1. **Lead — U.S. F-16 jet down near Hormuz.** A U.S. F-16 fighter jet
   went down near the Strait of Hormuz; the pilot ejected safely and
   was rescued by a U.S. drone boat, cause under investigation.
   (Reuters, Sky News, CBS, Fox News)
2. **Papua riots kill at least 62.** Two days of unrest across
   Indonesia's Papua region left at least 62 people dead and thousands
   displaced. (wire reports)
3. **Bolton sentenced to 6 months.** Former U.S. national security
   adviser John Bolton was jailed for retaining classified documents
   and fined $2.25 million. (AP)
4. **Ukraine talks move to Moscow & Dublin.** U.S.-brokered trilateral
   talks wrapped up in Abu Dhabi and envoys fanned out, while Russian
   missiles struck homes in Kyiv.
5. **Blast at Russian nuclear centre kills 5.** An explosion at the
   Sarov nuclear weapons research centre killed five employees.

Ticker: a fire in a Chinese traffic tunnel killed 26; President Trump
asked Congress for a $1.5 trillion defence budget.

## How it works

- `entry.png` — the poster itself, drawn at build time by
  `render_poster.py` (Pillow; a build tool, not run by the grader).
- `main.py` — the entry program. Python 3 standard library only, no
  network: it copies the shipped `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`) and verifies
  the copy's SHA-256 against the source, so every run writes exactly
  the same bytes.

Run it the way the grader does:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Spec check

- PNG, 1024×1024 px, 118,723 bytes (limit: 1 MiB, 1024×1024 px)
- Deterministic: two runs produce byte-identical output
  (SHA-256 `4e3c959691f09d4d74c099a397899f5367ed30a1abd852a86856527df566b315`)

Licensed under the MIT License (see `LICENSE`).
