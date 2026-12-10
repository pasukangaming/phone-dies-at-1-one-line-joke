# Phone Dies at 1%: One-Line Joke Contest

[![make.fun](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/pasukangaming/phone-dies-at-1-one-line-joke/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/pasukangaming/phone-dies-at-1-one-line-joke/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

An entry for the [make.fun bounty "Phone Dies at 1%: One-Line Joke Contest"](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29).

## The joke

> At 1%, my phone started typing its own goodbye text — 'tell the charger I loved—' and then it was gone.

103 characters, one line. The phone does not just die mid-sentence — it takes
over the goodbye itself, then runs out of words exactly when it runs out of
battery.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). Before writing it
checks the competition gate — one line, 1–140 characters, not only
whitespace — and after writing it reads the file back to confirm it matches
the line exactly.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
