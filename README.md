# Saturday 28 November 2026 — the world in one image

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/jonecode01-rgb/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/jonecode01-rgb/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

Built for make.fun's [Sum up 28 November's world news in one image](https://make.fun/bounty/news-image-20261128) bounty. Referral code: 2btztaza.

A code-rendered dense broadsheet summing up the world's news of
Saturday 28 November 2026: **40 stories across 11 regions**, each one
verified against Reuters, AP, AFP, BBC, Al Jazeera, Dawn, CNA, SCMP,
Wall Street Journal, Xinhua, Japan Times, Business Standard, NDTV
Profit, France 24, Khaleej Times, Sudan Tribune, MercoPress, Wccftech,
TweakTown, USA Today, The Independent, Canadian Press or Moneycontrol
reporting.

## What is in the image

- **3 hero stories**, each with a flat vector illustration: Taiwan
  voting in local elections and backing a return to nuclear power;
  Myanmar jets bombing a wedding in Moe Bye, killing at least 30;
  Zelenskyy offering a ceasefire along the current front lines.
- **11 secondary stories** with drawn glyphs: Russian energy strikes
  killing 10 in Ukraine; Labor routed in the Victoria election;
  a US judge slamming "weaponized" prosecutions; Trump demanding a
  probe into "fake" GDP figures; Pakistan sending troops to Saudi
  Arabia; Saudi defences downing a Riyadh-bound missile; Netanyahu
  offering Eisenkot first turn in a unity government; Citigroup's
  $35bn London bookkeeping error; Wall Street rebounding after the
  Thanksgiving rout; Google halting its Belgian AI data centre; and
  Sudan's Burhan accusing four neighbours of backing the RSF.
- **26 more stories** in the "ALSO ON" list, a dotted world map with
  numbered pins and a two-column key, a "THE DAY IN NUMBERS" stat
  strip, a UTC timeline, certainty tags on every story (CONFIRMED /
  OFFICIAL / REPORTED / CLAIM / ONGOING), and a footer source list.
- A **DATE CHECK** strip naming the near-miss stories from other days
  that were deliberately left out: the EU budget summit collapse
  (ended early Fri 27 Nov), OpenAI countersuing Apple (filed
  Fri 27 Nov), the FCC clearing SpaceX's 1m satellites (Tue 25 Nov),
  Lula naming Trabuco finance minister (Thu 27 Nov), Canada
  upholding Quebec's Bill 21 (Thu 27 Nov), the Australia–Solomon
  Islands treaty (Wed 25 Nov), Binance winning Bhutan approval
  (Fri 27 Nov), and the Spain general election itself (voting
  Sun 29 Nov).

## How it was made

`render.py` draws the whole broadsheet with PIL (no image model, no
photographs): the layout, the three flat hero illustrations, the small
story glyphs and the dotted world map (from public-domain Natural Earth
country outlines) are all code. `main.ts` copies the rendered
`entry.png` to the output directory; two runs write identical bytes.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`entry.png` is 1024x1024, 214,971 bytes, sha256
`74c5e463b1becb793b239393df665954d1abe0d189e0a090af01e5cc4a1c5542`.

## Licence

MIT — see LICENSE.
