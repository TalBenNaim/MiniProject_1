# AI usage

## Tool
Claude (Anthropic).

## Delegated tasks
Essentially the whole first version: model design, code for both notebooks, `main.py`, tests, figures, interpretation text, README and this file. The input was the assignment PDF and the dataset.

## Examples of important AI-generated code and suggestions
- Giving all three neurons the same target rate, so that only spike timing differs.
- `bursting_neuron`: solving for the mean pause so the long-run rate matches the target.
- `parse_memory`: a strict regular expression that raises on any unknown format.
- Comparing the RAM effect with and without other features, using `np.linalg.lstsq` on log price.

## Verification done by the AI
- Both notebooks executed from top to bottom with a fresh kernel.
- Assertions on spike order, refractory period, rates, irregular CV against theory, burst sizes, edge cases and seeds.
- `test_against_theory()` and `robustness_table()` in Q1, `test_raw_data()` in Q2.
- `validate()` in Q2: OS cross-table, every unique memory string next to its parsed result, row counts and SSD flag.

## Mistakes and assumptions that were challenged
- The first bootstrap crashed: resampled rows had duplicate index labels, which broke the join in the regression design matrix. Fixed with `reset_index(drop=True)`.
- CV2 was included as a measure of irregularity, but over 1000 runs it gave about 0.97 for both irregular and bursting neurons. It is not used to separate them.
- The raw RAM effect (+90% per doubling) overstates the relationship; with controls it is lower (+26% in the current model).

## Review and my decisions 

| Finding from the review | My decision | Result |
|---|---|---|
| Firing rate plot did not draw the last 200 ms | fix | now drawn with `stairs` |
| RAM model ignored GPU maker, resolution, screen size and storage capacity | fix | RAM effect per doubling went from +32% to +26% |
| Some ThinkPad P / ZBook laptops are labelled `Notebook` | fix | added to the audit and the outlier discussion |
| Outlier explanation was thin | fix | flagged laptops described |
| CV2 result was only half explained | fix | explanation and a numerical check added |
| Choice of plots was not justified | fix | reasons added |
| All output sits under one `main()` cell | keep as is | no change |
| CSV name and `data/` folder differed from the assignment | fix | file is now `laptop-price-dataset.csv` next to the notebooks |

## My own verification
I ran these checks myself

| Check | Expected |
|---|---|
| CSV row count | 1275 |
| Thinkpad P71 (spreadsheet row 565) | labelled `Notebook`, price 2999 |
| `OpSys` filter | `macOS` 13 and `Mac OS X` 8 |
| RAM = 64 GB | a single laptop |
| Highest price | 6099, Razer Blade Pro |
| Separate pandas code: missing, duplicates, mean, median, correlation, RAM medians, SSD count, price outliers | 0, 0, 1135, 989, 0.74, 1099 / 1895, 837, 28 |
| Irregular ISIs rebuilt with NumPy | minimum 2 ms, mean 100 ms, CV 0.98 |
| Experiment A: another seed | spike times change, bursting still clusters |
| Experiment B: regular `cv = 0` | equal intervals, the CV test fails |
| Experiment C: `BURST_ISI = 0.004` | bursts no longer recognised |
| Q2 model without the added features | RAM effect back to about +32% |
| Figures and memory parsing by eye | rate plot reaches 5 s, two ISI groups when bursting, parsed strings correct |

Detail on experiment C, confirmed by an AI rerun: *Restart & Run All* stops at the burst size assertion in `test_statistics`. Calling `classification_table()` with the changed threshold labels 99.9% of bursting neurons as irregular.
