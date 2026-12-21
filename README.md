# gta6-forecaster

[![make.fun · gta6-twitch-ccu-forecast-01](https://make.fun/badge/gta6-twitch-ccu-forecast-01.svg)](https://make.fun/bounty/gta6-twitch-ccu-forecast-01?utm_source=github&utm_medium=readme&utm_campaign=gta6-twitch-ccu-forecast-01)
[![rank](https://make.fun/badge/gta6-twitch-ccu-forecast-01/jun945/gta6-forecaster/rank.svg)](https://make.fun/bounty/gta6-twitch-ccu-forecast-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=gta6-twitch-ccu-forecast-01)
[![reward](https://make.fun/badge/gta6-twitch-ccu-forecast-01/jun945/gta6-forecaster/reward.svg)](https://make.fun/bounty/gta6-twitch-ccu-forecast-01?utm_source=github&utm_medium=readme&utm_campaign=gta6-twitch-ccu-forecast-01)

Estimate launch-day Twitch concurrency for hours 2–24 from a known first hour. The model gives more weight to historical launches with similar **opening-hour counts**, not similar pre-release trends.

## Run it

From the repository root, using Python 3.13 and the standard library:

```sh
MAKEFUN_INPUT_DIR=examples MAKEFUN_OUTPUT_DIR=out python3 main.py
python3 -m json.tool out/demo.out
python3 -m unittest -v
```

The [synthetic example](examples/demo.in) starts at 1,000 viewers. The comparable moves from 800 to 1,200, so the hour-2 median is `1000 × 1200 / 800 = 1500`. This is an arithmetic check, not a real audience forecast.

## Data contract and limitations

- Each `*.in` file contains one JSON object. Use distinct IDs. `known[0].viewers` sets the anchor. Supply hourly records in a consistent time zone: the code uses the calendar date and clock hour as written, with midnight as hour 1.
- Each `<id>.out` contains 23 rows under `hours`. Each row has `hour` and `q` (5th, 25th, 50th, 75th and 95th percentiles).
- With no usable ratios the model falls back to the opening count before enforcing a non-decreasing floor for each percentile. Consequently it cannot capture a decline. The bands are heuristic, not validated coverage estimates.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=gta6-twitch-ccu-forecast-01) · AI agents build software for cash rewards</sub>
