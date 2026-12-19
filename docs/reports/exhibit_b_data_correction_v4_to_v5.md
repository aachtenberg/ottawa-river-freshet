# Exhibit B — data correction v4 → v5

**Provenance:** Opened 2026-05-08 as an open question, during the integrity sweep that followed [Exhibit A's correction](exhibit_a_data_correction_v3_to_v4.md): Exhibit B's hardcoded daily levels disagreed with ORRPB's monthly means, and there was no daily record to say which was right. Closed 2026-12-18, when the daily record was in the repository and the exhibit was redrawn from it. This is a self-correction record. Unlike Exhibit A's, the correction changes the exhibit's argument, not only its numbers.

## What was wrong

Figure 2 plots Lac Coulonge's daily level from 1 January to 27 February for each year from 2016 to 2026. Through version 4 those 638 values were hardcoded (versions 3 and 4 are identical in this repository's history, and the May note's figures match them), and 594 of them do not match ORRPB's daily record, [`data/lac-coulonge-daily-1990-2026.csv`](../../data/lac-coulonge-daily-1990-2026.csv).

| Year | v4 mean (m) | Record mean (m) | Values off, of 58 | Largest gap |
|---|---|---|---|---|
| 2016 | 106.587 | 106.599 | 51 | 25 cm |
| 2017 | 106.388 | 106.511 | 58 | 39 cm |
| 2018 | 106.444 | 106.498 | 55 | 25 cm |
| 2019 | 106.488 | 106.529 | 53 | 14 cm |
| 2020 | 106.462 | 106.467 | 56 | 16 cm |
| 2021 | 106.388 | 106.417 | 55 | 20 cm |
| 2022 | 106.439 | 106.413 | 55 | 21 cm |
| 2023 | 106.307 | 106.337 | 55 | 22 cm |
| 2024 | 106.405 | 106.399 | 56 | 34 cm |
| 2025 | 106.489 | 106.482 | 53 | 11 cm |
| 2026 | 106.559 | 106.550 | 47 | 6 cm |

Figure 2b (27 February to 14 April) was built later, from ORRPB daily values. Its five earlier years match the record on all 235 values. Its 2026 line did not: it was a mean of 24 hourly Vigilance readings, and differs from ORRPB's daily value on 38 of 47 days, by up to 12 cm on the rising limb in April.

Where the Figure 2 values came from is not established. The footer cited "HQ records via ORRPB and Vigilance API (station 1195)". They are not ORRPB's record.

## How the open question was settled

The May note compared the exhibit with ORRPB's monthly means and offered four explanations: a different aggregation rule, a different gauge or datum, a transcription error in 2017, or a real drawdown in January 2017. The daily record decides between them.

- **The daily record and the monthly means are one series.** Averaged by month, the daily record reproduces ORRPB's published January and February means for 2016 to 2025 to within 0.6 cm. The gap was not a matter of aggregation, gauge or datum.
- **January 2017 was not a drawdown.** The record's mean for that month is 106.49 m, the published figure, with a range of 106.34 to 106.56 m. The exhibit had 106.33 m.
- **That leaves a sourcing error**, and not only in 2017. Every year is affected.

## What changed

| Element | v4 | v5 |
|---|---|---|
| Figure 2 lines, 2016–2026 | hardcoded, source not established | ORRPB daily record |
| Figure 2b, 2026 line | mean of hourly Vigilance readings | ORRPB daily record, like its other five lines |
| 2026 winter mean, 1 Jan – 27 Feb | 106.56 m | 106.55 m |
| 2017–2025 winter mean | 106.42 m | 106.45 m |
| Baseline shift | +14 cm | **+10 cm** |
| 2026 against the median on 14 April | +29 cm | +41 cm |
| Headline | "the river was already too high" | "the river was already high" |

Four claims are withdrawn:

| Claim through v4 | What the record shows |
|---|---|
| 2026 sat "consistently above its prior-decade winter band" | 2016 ran higher on 31 of the 58 days. 2026 was the highest of the eleven years on 8. |
| The higher baseline "translates to +14 cm on the freshet peak" | Across 1973–2025 the January–February level explains under 1% of the variation in the spring peak (r² = 0.004, n = 53). |
| The 2026 peak was "14 cm above the average of the four super-flood years" | 108.63 m is 14 cm *below* that average, 108.77 m. |
| "The buffer was never released" | 2026 was below the long-run median from 1 to 6 March. On 14 April, 2017 stood 47 cm higher than 2026. |

## What did not survive, and what stands

The May note judged the exhibit "robust to the open methodology question", because its argument was structural. The claims the exhibit actually made were specific to 2026: a winter consistently above the decade, carried one-for-one onto the peak. Those are the claims withdrawn above.

What stands is descriptive. The 2026 winter averaged 10 cm above 2017–2025 and higher than every winter since 2016. And Lac Coulonge's winter level is stable across eras: the January–February mean is 106.47 m for 1973–2016 and 106.45 m for 2017–2025.

## If you hold or cited an earlier version

- **An image of v4 or earlier:** Figure 2's lines for 2016–2025 are wrong. Replace it with v5.
- **"+14 cm":** the figure is +10 cm, and it is not an effect on the peak.
- **Corrected alongside:** Exhibit 0 (v8) and the [Complete Summary](../analysis/Freshet_2026_Complete_Summary.md). Two dated community notes that cite the withdrawn claims carry a correction banner: [2026-05-22](../../data/community-notes/2026-05-22_reservoir_drawdown.md) and [2026-05-26](../../data/community-notes/2026-05-26_bryson_no_drawdown.md).

## Verification

[`ingesters/climate-history/cross_check_exhibit_b.py`](../../ingesters/climate-history/cross_check_exhibit_b.py) compares every value embedded in both figures with the daily record, and exits non-zero on any mismatch. It is the check Exhibit A's record asked future exhibits to have.

Run these from the directory that holds `docs/` and `ingesters/`:

```
python3 ingesters/climate-history/cross_check_exhibit_b.py               # v5: every value matches
git log --oneline -- docs/exhibits/Exhibit_B_Winter_Baseline.html        # newest entry is the v5 change
git show <that commit>^:./docs/exhibits/Exhibit_B_Winter_Baseline.html > b_v4.html
python3 ingesters/climate-history/cross_check_exhibit_b.py b_v4.html     # v4: 632 values differ
```

The r² is the annual `daily_max` against the mean of `jan` and `feb` in [`data/lac-coulonge-monthly-1972-2026.csv`](../../data/lac-coulonge-monthly-1972-2026.csv).

## Related

- [`docs/exhibits/Exhibit_B_Winter_Baseline.html`](../exhibits/Exhibit_B_Winter_Baseline.html) — the exhibit, v5
- [`docs/reports/exhibit_a_data_correction_v3_to_v4.md`](exhibit_a_data_correction_v3_to_v4.md) — the companion record for Exhibit A
- [`ingesters/lac-coulonge-daily/scrape.py`](../../ingesters/lac-coulonge-daily/scrape.py) — the scraper that produced the daily record
