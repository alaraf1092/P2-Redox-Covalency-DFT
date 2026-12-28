# Phase VIII-C4b: PDOS numerical robustness

## Objective

Test sensitivity to integration method and energy
window selection using the archived VIII-C4a spectra.

## Method

- Trapezoidal and Simpson quadrature.
- Multiple occupied energy windows.
- Multiple valence and conduction edge windows.
- Spin-channel decomposition.
- Signed oxygen localization ratios.
- Reproduction of original occupied integrals.

The original 18 full occupied group integrals
were reproduced by the C4b analysis.

The detailed numerical results and integration
method differences are retained in the CSV tables.

## Interpretation

The dominant extraction-associated spectral changes
should be distinguished from very small net changes
between the magnetic branches.

Signed localization ratios can exceed 100 percent
when different groups compensate one another.

Ratios with small denominators require caution.

Agreement between integration methods is not a
substitute for convergence of the underlying DFT
calculation or independent occupation-weighted
PROCAR validation.

## Portable reproduction

Use reproduce_c4b.py to execute the original script
against the adjacent curated VIII-C4a spectra.

The wrapper uses a temporary directory and leaves
the archived results unchanged.
