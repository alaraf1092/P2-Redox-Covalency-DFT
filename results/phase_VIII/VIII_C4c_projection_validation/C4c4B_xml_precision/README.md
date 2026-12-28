# C4c.4B | XML reconstruction and projection precision

## Objective

Investigate accumulated projection precision effects
using the orbital weights stored in vasprun.xml.

## Controlled experiment

XML4 retains the four-decimal orbital projection values
available in the archived XML outputs.

XML3 applies controlled three-decimal half-even rounding
to those same XML4 projections.

Both reconstructions use identical PROCAR band
occupations and k-point weights.

The analysis validates the spin channels, orbital order,
band indices, k-point counts and matching eigenvalues.

## Numerical outcome

Four-decimal XML reconstruction substantially improves
agreement with integrated OUTCAR projected totals.

The absolute discrepancy decreases by approximately
93–94% relative to the three-decimal PROCAR sums.

Reducing XML4 projections to three decimals produces
renewed accumulated underestimation and demonstrates
the importance of projection output precision.

The controlled XML3 values differ from actual PROCAR
values because controlled rounding of already printed
XML projections does not reproduce every detail of the
original output-generation process.

## Files

- [Analysis script](analyze_c4c4b.py)
- [XML atomic occupations](C4c4B_XML_atomic.csv)
- [Site comparison](C4c4B_site_comparison.csv)
- [Group changes](C4c4B_group_changes.csv)
- [Precision checks](C4c4B_precision_checks.csv)
- [Error statistics](C4c4B_error_statistics.csv)
- [Analysis report](C4c4B_report.txt)

## Interpretation

Four-decimal reconstruction provides a higher-resolution
check on the PDOS and OUTCAR trends.

Residual printing effects and shared PAW projection
assumptions remain relevant to quantitative interpretation.
