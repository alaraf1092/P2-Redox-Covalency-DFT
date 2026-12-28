# C4c.2 | Occupation-weighted PROCAR extraction

## Objective

Cross-check orbital-resolved PDOS integration using
band occupations, k-point weights and orbital projections
from spin-polarized PROCAR files.

## Method

For each atom, orbital and spin channel, the projected
population is evaluated by summing the product of
k-point weight, band occupation and orbital projection.

    N(i,l,s) = sum(k,n) w(k) f(n,k,s) P(i,l,n,k,s)

Spin-summed occupation and signed projected spin follow
from the sum and difference of the two spin populations.

## Electron conservation

| System | Spin up | Spin down | Total | Magnetization |
|---|---:|---:|---:|---:|
| Na12 FIM | 279 | 264 | 543 | 15 |
| Na11 FIM | 276 | 260 | 536 | 16 |
| Na11 FLIP | 266 | 270 | 536 | −4 |

The combined extraction processed 106,080 projection
blocks. The maximum electron-count discrepancy was
below 4 × 10⁻¹⁰ electrons.

Occupation-weighted band electron counts and summed PAW
orbital projections represent different quantities.

## Files

- [Analysis script](analyze_c4c.py)
- [Atomic occupations](C4c_atomic_occupations.csv)
- [Electron checks](C4c_electron_checks.csv)
- [PDOS comparison](C4c_vs_C4a.csv)
- [Analysis report](C4c_report.txt)

## Limitation

Three-decimal PROCAR orbital output introduces
accumulated numerical sensitivity.

See the [XML precision experiment](../C4c4B_xml_precision/README.md).
