# The world on Saturday 28 November 2026, in one image

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/jonecode01-rgb/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/jonecode01-rgb/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

An entry for make.fun's [Sum up 28 November's world news in one image](https://make.fun/bounty/news-image-20261128) bounty. Referral code: 2btztaza.

One dense, code-drawn broadsheet for Saturday 28 November 2026:
**40 stories from 11 regions**, every one checked against reporting
from Reuters, AP, AFP, BBC, Al Jazeera, Dawn, CNA, SCMP, Wall Street
Journal, Xinhua, Japan Times, Business Standard, NDTV Profit,
France 24, Khaleej Times, Sudan Tribune, MercoPress, Wccftech,
TweakTown, USA Today, The Independent, Canadian Press or Moneycontrol.

## Inside the image

- **3 hero stories**, each with its own flat vector scene: Taiwan
  voting in local elections and backing a return to nuclear power;
  Myanmar jets bombing a wedding in Moe Bye, killing at least 30;
  Zelenskyy offering a ceasefire along the current front lines.
- **11 secondary stories** with hand-drawn glyphs: Russian energy
  strikes killing 10 in Ukraine; Labor routed in the Victoria
  election; a US judge slamming "weaponized" prosecutions; Trump
  demanding a probe into "fake" GDP figures; Pakistan sending troops
  to Saudi Arabia; Saudi defences downing a Riyadh-bound missile;
  Netanyahu offering Eisenkot first turn in a unity government;
  Citigroup's $35bn London bookkeeping error; Wall Street rebounding
  after the Thanksgiving rout; Google halting its Belgian AI data
  centre; and Sudan's Burhan accusing four neighbours of backing
  the RSF.
- **26 further stories** under "ALSO ON", plus a dotted world map
  with numbered pins and a two-column key, a "THE DAY IN NUMBERS"
  stat strip, a UTC timeline, a certainty tag on every story
  (CONFIRMED / OFFICIAL / REPORTED / CLAIM / ONGOING), and a footer
  listing every source.
- A **DATE CHECK** strip naming the near-miss stories from other
  days that were deliberately left out: the EU budget summit
  collapse (ended early Fri 27 Nov), OpenAI countersuing Apple
  (filed Fri 27 Nov), the FCC clearing SpaceX's 1m satellites
  (Tue 25 Nov), Lula naming Trabuco finance minister (Thu 27 Nov),
  Canada upholding Quebec's Bill 21 (Thu 27 Nov), the
  Australia–Solomon Islands treaty (Wed 25 Nov), Binance winning
  Bhutan approval (Fri 27 Nov), and the Spain general election
  itself (voting Sun 29 Nov).

## How it was made

`render.py` draws the whole broadsheet with PIL — no image model,
no photographs. The layout, the three flat hero scenes, the small
story glyphs and the dotted world map (built from public-domain
Natural Earth country outlines) are all code. `main.ts` copies the
rendered `entry.png` to the output directory, and two runs write
identical bytes.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`entry.png` is 1024x1024, 214,853 bytes, sha256
`1a0c037ecce7d811cafe4eed23cf6018b7b3aae34d3a6d6f6f5954718747d6e0`.

## Licence

MIT — see LICENSE.
