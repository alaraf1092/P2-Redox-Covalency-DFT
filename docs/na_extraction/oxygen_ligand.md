# Oxygen Ligand Response: IV-H.2 Analysis

## Overview

Analysis of oxygen site-projected magnetic moments under Fe13/Fe16 spin flip
in IV-H.2 (ENCUT 900 eV, Gamma 5x5x4, ISIF=3 full relaxation, EDIFFG -0.01 eV/A).

## Key Finding

12 of 36 oxygen sites show significant moment reduction (~0.20 muB each)
when Fe13 and Fe16 are flipped from spin-up to spin-down. The remaining 24
sites are essentially unaffected (drop < 0.01 muB).

**Selection rule:** Every responsive O has at least one flipped Fe (Fe13 or
Fe16) as a nearest TM neighbour within 2.4 A. No non-responsive O has a
flipped Fe neighbour. 6 responsive O neighbour Fe13, 6 neighbour Fe16,
with no overlap.

**Mechanism:** Linear spin superposition / nearest-neighbour cancellation.
- Responsive O coordination: Fe(up) + Fe_flipped + Mn(down)
- FIM moment ~0.25 muB; flip moment ~0.05 muB; drop ~0.20 muB
- Per-Fe-neighbour contribution: ~+/-0.09 muB; per-Mn-neighbour: ~+0.05 muB
- 12 x 0.20 = 2.4 muB = total summed reduction (2.414 muB)

## Cross-vacancy consistency

Identical 12-site set found independently in:
- Vac02 (relaxed IV-H.2): sum |m(O)| FIM 7.557 -> flip 5.143 (-31.9%)
- Vac11 (relaxed IV-H.2): sum |m(O)| FIM 7.579 -> flip 5.161 (-31.9%)
- Vac02 (fixed-geometry static, earlier): 7.557 -> 5.140 (-32.0%)

## Mn oxidation state confirmation

Mn28 and Mn29 identified as Mn3+ by two independent probes:

1. Site-projected moments: |m| ~ 3.90 muB vs ~3.27 muB for Mn4+
2. Jahn-Teller elongation: 2 long Mn-O bonds (~2.15-2.20 A) + 4 short
   (~1.92-2.05 A), mean Mn-O 2.045-2.049 A vs 1.946-1.950 A for Mn4+

Both markers are identical across all four runs (2 vacancies x 2 magnetic
states), confirming Mn redox inventory is unchanged by the spin flip.

## Data

Per-site moments and TM neighbour mapping:
`05_results/na_extraction/oxygen_site_response_IVH2.csv`

## Note

The O moment reduction is a spin cancellation effect, not evidence of
covalency change. Charge-based analysis (Bader) is needed to assess
whether Fe-O/Mn-O charge redistribution accompanies the spin change.
