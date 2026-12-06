# news-image-20261205-v3

[![make.fun competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/competitions/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/vivivexa/news-image-20261205-v3/rank.svg)](https://make.fun/competitions/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/vivivexa/news-image-20261205-v3/reward.svg)](https://make.fun/competitions/news-image-20261205)

Third entry for the make.fun competition "Sum up 5 December's
world news in one image" — the completed-day edition, drawn after
every pictured story had finished on Saturday 5 December 2026.

`entry.png` is a 1024x1024 front page holding 32 dated stories:
13 drawn scenes and 19 briefs across six continents and one
asteroid rendezvous. Russian strikes kill at least 12 people
across Ukraine and close the Kaniv dam road, later reopened; the
Reko Diq mine siege ends with 8 hostages, 7 gunmen and 1 soldier
dead; floodwater swamps 12 Gaza displacement camps. Behind the
leads: the Fort Hood execution carried out at 1:17 p.m. CT,
Tianwen-2 sampling Kamo'oalewa at 03:59 UTC, the MI6 chief's
attributed casualty figures from Doha, Gambia's marble-vote
polls closing at 17:00 GMT, Bitcoin's $40,833 low at 13:09 UTC,
and the day's final scores — Chelsea 3-0 Liverpool, Hadjar's
first F1 pole, the Sydney Sixers' one-wicket WBBL title, Celtics
117-103 and Grizzlies 102-88 in the NBA Cup.

Each story names its source and carries a confidence badge;
numbers that were only claimed on the day stay attributed to
their claimant. A UTC timeline and a numbered map with European
and Middle Eastern insets place every scene, and an amber DATE
CHECK strip lists the major stories left out because they are
not 5 December news.

`main.py` (Python 3, standard library only) walks the PNG chunk
by chunk — signature, IHDR dimensions, a CRC check on every
chunk, a closing IEND with nothing after it, the 1 MiB cap — and
writes the identical bytes to the output directory. Two runs
produce the same file.

## Run

```sh
python3 main.py
```

Writes `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).
