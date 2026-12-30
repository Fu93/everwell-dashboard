# Everwell | Which visit comes first?

A coordinator can review a fictional caseload, compare recent wearable readings with each person's own baseline, schedule a visit and record an outcome. **Simulated data only. No diagnosis, alerts or real scheduling.**

[Open the dashboard](https://fu93.github.io/everwell-dashboard/) · [Explore the four-role care circle](https://fu93.github.io/everwell/app.html) · [Project background](https://github.com/Fu93/everwell)

![Rosa has four readings on 27 October and none on the following two days. Her three-day averages are withheld.](docs/recent-readings.png)

*Rosa has 90% completeness over 30 days. In the latest three days, only four of 15 possible readings arrived.*

## Try a missing-data case

1. Filter **Data gap**. Carlo has no readings in the last three days. Rosa has one day available for four of the five measures.
2. Compare their charts with a client who has all three readings. The dashboard shows the number of observed days and withholds incomplete averages and percentage changes.
3. Record **No issue** for Rosa. The visit outcome changes, but the device still needs attention. A follow-up or escalation can raise the visit priority. Reload to reset the 12 fictional records.

## What the demonstration computes

| Feature | Evidence and boundary |
|---|---|
| Personal range | For each metric, the first 28 simulated days supply the median and median absolute deviation. The spread uses the larger of 1.4826 times that deviation and the scenario's noise floor. |
| Recent readings | Daily observations feed the three-day average. Missing points remain gaps in the 7-day and 30-day charts. |
| Priorities | The starting flags and explanations are written examples. The coordinator chooses subsequent outcomes. This page makes no model or wearable API calls. |

The University of Glasgow MGT4114 Group 3 developed the venture concept. Hao En Fu built this triage interface and the companion prototype with AI coding assistance. The two browser demos have separate state. Consent changes in the care-circle example do not transfer here.

Open [index.html](index.html) locally. Chart.js and its plug-in are bundled. To repeat the [browser checks](tests/test_dashboard.py), install `pytest` and `playwright`, run `python -m playwright install chromium` and then `python -m pytest -q`. Keep real client details out of the demo.
