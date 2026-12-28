# Phase VIII-C4c numerical synthesis

## Research system

P2 Na12Fe9Mn9O36 parent and Na11 Vac11
FIM and Fe-spin-flipped configurations.

## Purpose

Reproduce the consolidated occupation, spin,
oxygen localization and numerical sensitivity
analysis from archived numerical inputs.

## Reproduction

Use the recorded Python environment or a compatible
environment with NumPy and pandas installed.

From the directory containing the extracted package
directory, execute the following commands.

    cd package
    sha256sum -c SOURCE_SHA256SUMS
    sha256sum -c OUTPUT_SHA256SUMS
    cd ..
    mkdir -p reproduction/results
    cp package/analyze_c4c5.py reproduction/
    cp -a package/inputs reproduction/
    cd reproduction
    python analyze_c4c5.py > results/C4c5_report.txt
    cd ..
    python package/verify_reproduction.py

The original results remain available in package/results/.

The verification script expects sibling package/
and reproduction/ directories under the same
working directory.

Exact output reproduction requires the recorded
Python, NumPy and pandas versions.

## Analysis coverage

- Matched periodic atom correspondence
- Site-resolved occupation changes
- Projected spin changes
- Mn-site ranking
- Oxygen-ligand localization
- Magnetic branch comparison
- Projection printing precision sensitivity
- PDOS integration sensitivity

## Methodological scope

This package reproduces the final numerical synthesis
from processed data. Repeating the original VASP
calculations and raw XML extraction requires the
corresponding upstream datasets and analysis scripts.

PDOS, OUTCAR, PROCAR and XML projections share
the underlying electronic structure calculation.

XML3 represents controlled three-decimal rounding.
XML4 retains four-decimal printed projection values.

Method spreads characterize numerical sensitivity.
They are not statistical confidence intervals.

See results/SCIENTIFIC_LIMITATIONS.md for the
interpretation boundaries.

## Provenance

The archived atomic mapping originates from commit
c27fa4983af12d529ef19264c283dd3b6150c0e1.
