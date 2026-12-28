# Amazon ML Summer School Week 1

## Exercise and observations

The example uses synthetic quiz marks. A pass starts at 50. Missing scores and values outside 0 to 100 are skipped, while zero is retained.

Six of the eight training entries are valid. Their mean is 62.83 and four of the six pass. The baseline always predicts the most common training label. It predicts Pass for every test case, so it gets 3 of 5 correct (60%). The two errors are 35 and 44. The test scores do not affect the choice of label.

This small example is for learning. The 15 checks test the program logic. They do not measure model accuracy.

## Run on macOS

Open Terminal in this folder. Only Python 3 and its standard library are needed.

```sh
python3 baseline.py --demo
python3 baseline.py
python3 baseline.py --verbose
```

## Baseline results

The run on 28 December 2026 used Python 3.14.3 on macOS. The full inputs, expected values and actual values are in [results.txt](results.txt).

```text
valid_scores           3/3 passed
mean_score             3/3 passed
pass_count             3/3 passed
majority_label         3/3 passed
accuracy               3/3 passed
Total                  15/15 passed
```

Each function has three checks. A failed check makes the program exit with a nonzero status.
