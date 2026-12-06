[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/harryypotterzz/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/harryypotterzz/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# Sunday, 6 December 2026 — The World's News in One Image

A program that draws one newspaper front page — the whole of Sunday 6
December 2026's world news in a single 1024×1024 image. The day's lead: the
US Army's firing-squad execution of the Fort Hood gunman, the first American
military execution since 1961, with a tunnel blaze killing 26 in China, the
Saudi-led coalition hitting back at the Houthis, eight hostages killed at a
Barrick mine in Pakistan, and a UK spy chief putting Russian war dead above
600,000 filling the rest of the page.

## Run it

```sh
python3 main.py
```

Writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`). Python 3.13
standard library only — no network, no third-party packages, no external
fonts or images. The 5×7 bitmap font, the layout, and the PNG encoder are all
written from scratch in `main.py`. Run it twice and the two files are
byte-identical (same SHA-256).

## Layout

- **Masthead** — "THE WORLD TODAY" with the day in large type: SUNDAY 6
  DECEMBER 2026.
- **Lead story** — the Fort Hood firing-squad execution, with a drawn US
  flag and a "FIRST IN 65 YEARS" panel.
- **Two big cards** — the Jikeng tunnel blaze that killed 26 in Fujian
  (flame), and the Saudi-led coalition's decisive response as the Houthis
  threaten Riyadh (desert sun).
- **Three more stories** — eight hostages killed at Barrick's Reko Diq mine
  in Pakistan, the UK spy chief's 600,000 Russian troops killed, and
  China's satellite-based missile interception test.
- **Three tech and trade stories** — Nvidia delaying its 10-Q filing, the
  crypto weakness found by OpenAI and Anthropic, and TSMC breaking ground
  on its fifth Arizona fab.
- **Footer briefs** — Mangione saying he is "not a hero", House Democrats
  winning 258 seats, a man shot by ICE in critical condition, 62 killed in
  Nigeria, and China's mine blast probe.

## Story list (summary)

1. United States — former Maj. Nidal Hasan executed by firing squad at Fort
   Hood, first US military execution since 1961; pronounced dead 1:17 pm
   CST; Supreme Court twice refused to halt it.
2. China — truck fire in the Jikeng tunnel, Fujian, kills 26; world's
   deadliest road tunnel fire in years; driver in custody.
3. Yemen / Saudi Arabia — Saudi-led coalition launches a decisive military
   response to Houthi attacks; Houthis threaten Riyadh sites.
4. Pakistan — 8 hostages killed (1 Australian, 2 South Africans, 5
   Pakistanis) in the attack on Barrick's Reko Diq mine; all 7 gunmen
   killed.
5. Ukraine — UK spy chief says more than 600,000 Russian troops have been
   killed since the 2022 invasion.
6. China — satellite-based missile interception test: an orbiting satellite
   launched a projectile at a ground-fired missile, a first.
7. United States — Nvidia delays its 10-Q filing over internal control
   weaknesses; Jensen Huang under independent investigation.
8. Tech — OpenAI and Anthropic jointly report weaknesses in the
   cryptography underpinning internet security.
9. United States — TSMC breaks ground on its fifth Arizona fab with Trump
   attending; 300% tariff warning for firms not building in the US.
10. United States — Luigi Mangione says he is "not a hero" and apologises;
    lawyers ask for a 25-year maximum sentence.
11. United States — House Democrats secure 258 House seats, their largest
    majority since 1992.
12. United States — man shot by ICE agents in San Antonio in critical but
    stable condition.

Full facts and sources: see [NEWS.md](NEWS.md).
