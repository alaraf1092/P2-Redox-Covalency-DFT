# C4c.4A | Integrated OUTCAR validation

## Objective

Compare occupied Fe-d, Mn-d and O-p weights against
the integrated orbital populations and magnetization
tables reported in OUTCAR.

The analysis covers 162 matched site-orbital records
across the three configurations.

## Target Mn occupation

| Configuration | OUTCAR | PDOS | PROCAR |
|---|---:|---:|---:|
| Na12 FIM | 4.832 | 4.831626 | 4.744770 |
| Na11 FIM | 4.802 | 4.801702 | 4.722860 |
| Na11 FLIP | 4.802 | 4.801883 | 4.727420 |

At the target Mn site, the PDOS-integrated occupations
agree with the displayed OUTCAR rounding precision.

The integrated populations provide a consistency
reference for investigating accumulated projection
printing errors.

## Files

- [Analysis script](analyze_c4c4a.py)
- [OUTCAR atomic populations](C4c4A_OUTCAR_atomic.csv)
- [Site comparison](C4c4A_site_comparison.csv)
- [Error statistics](C4c4A_error_statistics.csv)
- [Projected totals](C4c4A_projected_totals.csv)
- [Analysis report](C4c4A_report.txt)

## Limitation

OUTCAR orbital populations also retain finite
printing precision. Small site differences require
appropriate numerical caution.
