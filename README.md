# Friday 5 PM Hotfix

[![make.fun competition](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![make.fun rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/TejashPrakash/friday-5pm-hotfix/rank.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![make.fun reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/TejashPrakash/friday-5pm-hotfix/reward.svg)](https://make.fun/c/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

`main.py` writes one git commit line for a Friday 5 PM production hotfix:

```
fix(checkout): revert Friday 5pm deploy double-charging customers
```

## Run

```
python main.py
```

Writes the single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set, otherwise to `/output/entry.txt`. The line is 65
characters, inside the 1-100 character gate. The program never crashes on
a write failure; it falls back to a local `output/entry.txt`.

See `candidates.txt` for the 48 candidates considered and
`evaluation.txt` for how they were judged against the competition criteria.

## License

MIT. See `LICENSE`.
