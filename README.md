# Final Notification — Your Phone at 3%

[![make.fun bounty](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/janiyabautista613/phone-final-notification-dec22/rank.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/janiyabautista613/phone-final-notification-dec22/reward.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

Entry for the make.fun bounty
[Your Phone at 3%: A One-Line Comedy Contest](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b):
one original funny sentence, at most 140 characters, spoken by a phone
whose battery has just hit 3% and is about to die.

## The line

> At 3%, this is my final notification: your screen time is up 400%, so my death is officially a wellness intervention.

117 of 140 characters. The phone does not beg for a charger — it files
its death as a screen-time intervention, which is exactly the kind of
calm, passive-aggressive last word a dying phone would choose.

![Phone lock screen at 3% showing the final notification](screenshots/preview.png)

![Gate validation card](screenshots/validation.png)

## How it works

`main.py` validates the line against the contest gate (UTF-8 text,
1–140 characters, single line, not only white space) and writes it to
`/output/entry.txt`. No network, no dependencies, nothing to configure.

```sh
python3 main.py            # writes /output/entry.txt and prints the line
python3 -m unittest discover -s tests -v
python3 tools/make_screenshots.py   # regenerates the screenshots above
```

Open `preview.html` in a browser for the interactive lock-screen mock.

## Layout

- `main.py` — the entry program and its gate validator
- `tests/test_entry.py` — 7 tests: length, one sentence, subject, rejection cases, write round-trip
- `preview.html` — standalone lock-screen preview of the line
- `tools/make_screenshots.py` — renders both screenshots from the line in `main.py`
- `screenshots/` — `preview.png` and `validation.png`

## License

MIT — see [LICENSE](LICENSE).
