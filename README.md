# Everwell | Planning home visits

A coordinator can prioritise visits for 12 fictional clients, compare recent wearable readings with each person’s usual range and record the outcome of a visit.

[Open the dashboard](https://fu93.github.io/everwell-dashboard/) · [Try the four-role care app](https://fu93.github.io/everwell/app.html) · [Project background](https://github.com/Fu93/everwell)

![Rosa’s dashboard shows readings by day, three-day averages and a data gap](docs/recent-readings.png)

*Rosa’s watch supplied 90% of expected readings over 30 days. In the last three days, just four of 15 arrived.*

## Review Rosa’s visit

1. Select **Data gap** and open **Rosa Marino**. The daily counts show four readings on 27 October and none on the next two days.
2. Go back to **All** and open **Maria Rossi**. Compare her three-day averages with the dashes on Rosa’s screen. Each measure needs a reading on all three days.
3. Return to Rosa, select **Schedule visit**, then choose **No issue** and **Save outcome**. The visit is complete and the device still needs a sync check.

Refresh to reset the simulation. The [care app](https://github.com/Fu93/everwell) uses a separate set of records for exploring consent.

## How the dashboard works

The starting priorities follow written scenarios. Each visit outcome updates the priority list, while the charts retain the original readings. Gaps stay visible on both the 7-day and 30-day charts.

<details>
<summary>How the personal range is calculated</summary>

For each measure, the dashboard uses the first 28 days to calculate the median and median absolute deviation. It takes the larger of 1.4826 times that deviation and the scenario’s noise floor as the spread. The shaded range extends two spreads on either side of the median, with a lower bound of zero.

</details>

Our **MGT4114 Group 3** team at the University of Glasgow developed the service concept. I built the dashboard and the companion care app with AI coding tools.

## Run locally

Open [index.html](index.html) in a browser. Chart.js and its plug-in are bundled. To run the [browser checks](tests/test_dashboard.py), install `pytest` and `playwright`, run `python -m playwright install chromium` and then `python -m pytest -q`.

*Visits and readings are simulated for coursework. Use only the sample data. The demo provides no medical advice.*
