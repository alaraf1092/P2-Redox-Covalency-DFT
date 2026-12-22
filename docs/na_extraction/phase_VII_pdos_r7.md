# PDOS: spin-selective O 2p redistribution (R7, final)

## Summary

Spin-resolved orbital population analysis reveals pronounced spin-charge
decoupling at responsive oxygen sites in both Vac02 and Vac11. Reversal of
two Fe magnetic moments (Fe13/Fe16) induces a redistribution of
approximately 0.094 occupied O 2p electrons per responsive oxygen between
spin channels, reducing the projected oxygen magnetic moment by
approximately 0.19 μB per site.

Fixed-geometry calculations for Vac02 demonstrate that this magnetic
response is predominantly controlled by the spin configuration, with
geometry-induced and spin-geometry interaction contributions below 1% of
the dominant spin response when evaluated using mean absolute site-level
moment changes.

The spin-only and geometry-only perturbations produce small, opposing
changes in the net occupied O 2p population, resulting in near
cancellation between the independently relaxed configurations. Together
with the Bader population analysis, these observations support a
spin-polarization-driven electronic response consistent with
spin-dependent transition-metal-oxygen hybridization, without evidence of
substantial net oxygen charge redistribution in the configurations
examined.

## Method

PDOS (DOSCAR) and EIGENVAL were parsed from six existing static/relaxed
runs (zero new VASP jobs): Vac11 FIM and Fe13/Fe16-flipped (fine-FFT-grid
static pair), and the Vac02 factorial set Q1 (FIM geometry, FIM spin), Q2
(flip geometry, flip spin), Q3 (FIM geometry, flip spin, cross-static),
Q4 (flip geometry, FIM spin, cross-static).

Validation gates applied before any physics was reported: total electron
count (536.0000, all six runs), total spin moment (+16 / -4 μB), Fe13/Fe16
local moment sign, EIGENVAL band-numbering and k-weight-sum checks, no
fractional occupations, geometry equality for the two fixed-geometry pairs
(Q1 vs Q3, Q2 vs Q4: max lattice difference and max atom shift both
0.00e+00 A), and independent confirmation that the 12 largest-|Δm| sites in
each dataset's own PDOS match the responsive-oxygen set identified earlier
in earlier magnetic-response analysis (O32, O33, O34, O35, O37, O38, O48, O50, O51,
O52, O53, O56).

Occupied-state populations were obtained by integrating atomic PDOS
(trapezoidal cumulative sum over energy, not rectangular) from the bottom
of the DOSCAR energy grid up to a midgap cutoff, (VBM + CBM)/2, computed
independently for each dataset from its own EIGENVAL. Cutoff sensitivity
was tested at 40%, 50% and 60% of the gap width above the VBM; all
reported quantities were unchanged at the reported precision. This
establishes numerical insensitivity within the tested gap interval, not
identically zero DOS throughout the entire gap.

## Results

### Site-level occupied O 2p populations (midgap cutoff)

ΔN = change in total occupied O 2p electrons per site (spin up + spin
down). Δm = change in O 2p spin moment per site (spin up - spin down).

| Comparison | Group | ΔN mean | ΔN mean\|·\| | ΔN rms | ΔN max\|·\| | Δm mean | Δm mean\|·\| | Δm rms | Δm max\|·\| |
|---|---|---|---|---|---|---|---|---|---|
| Vac11 total (FIM->flip) | responsive 12 | +0.0001 | 0.0005 | 0.0006 | 0.0010 | -0.1875 | 0.1875 | 0.1877 | 0.2017 |
| Vac11 total (FIM->flip) | other 24 | +0.0000 | 0.0002 | 0.0002 | 0.0005 | -0.0019 | 0.0019 | 0.0030 | 0.0066 |
| Vac02 total (Q2-Q1) | responsive 12 | +0.0000 | 0.0005 | 0.0006 | 0.0009 | -0.1874 | 0.1874 | 0.1877 | 0.2058 |
| Vac02 total (Q2-Q1) | other 24 | -0.0000 | 0.0002 | 0.0003 | 0.0007 | -0.0019 | 0.0019 | 0.0030 | 0.0065 |
| Vac02 spin, FIM geometry (Q3-Q1) | responsive 12 | -0.0015 | 0.0015 | 0.0017 | 0.0032 | -0.1888 | 0.1888 | 0.1890 | 0.2066 |
| Vac02 spin, flip geometry (Q2-Q4) | responsive 12 | -0.0016 | 0.0016 | 0.0019 | 0.0035 | -0.1878 | 0.1878 | 0.1881 | 0.2064 |
| Vac02 geometry, FIM spin (Q4-Q1) | responsive 12 | +0.0016 | 0.0016 | 0.0018 | 0.0032 | +0.0004 | 0.0009 | 0.0010 | 0.0020 |
| Vac02 geometry, flip spin (Q2-Q3) | responsive 12 | +0.0015 | 0.0015 | 0.0016 | 0.0027 | +0.0014 | 0.0014 | 0.0016 | 0.0029 |
| Vac02 interaction (Q2-Q3-Q4+Q1) | responsive 12 | -0.0001 | 0.0002 | 0.0002 | 0.0005 | +0.0010 | **0.0011** | 0.0013 | 0.0022 |
| Vac02 interaction (Q2-Q3-Q4+Q1) | other 24 | +0.0000 | 0.0000 | 0.0000 | 0.0001 | +0.0000 | 0.0000 | 0.0001 | 0.0002 |

Correction (ChatGPT R7 final review, item 2): the interaction term's mean
absolute Δm is **0.0011 μB**, not 0.0022 μB. 0.0022 μB is the max|·| value
for that row, not the mean.

The geometry and interaction contributions to Δm (mean|·| 0.0009-0.0014 μB
and 0.0011 μB respectively) are both below 1% of the dominant spin
response (mean|·| 0.1878-0.1888 μB).

### Cutoff test (responsive O, mean ΔN / mean Δm, 40/50/60% of gap)

| Comparison | 40% | 50% | 60% |
|---|---|---|---|
| Vac11 total | +0.00009 (-0.18750) | +0.00009 (-0.18750) | +0.00009 (-0.18750) |
| Vac02 total (Q2-Q1) | +0.00001 (-0.18743) | +0.00001 (-0.18743) | +0.00001 (-0.18743) |
| Vac02 spin (FIM geom) | -0.00148 (-0.18878) | -0.00148 (-0.18878) | -0.00148 (-0.18878) |
| Vac02 spin (flip geom) | -0.00158 (-0.18783) | -0.00158 (-0.18783) | -0.00158 (-0.18783) |
| Vac02 geometry (FIM spin) | +0.00159 (+0.00041) | +0.00159 (+0.00041) | +0.00159 (+0.00041) |
| Vac02 geometry (flip spin) | +0.00149 (+0.00136) | +0.00149 (+0.00136) | +0.00149 (+0.00136) |
| Vac02 interaction | -0.00009 (+0.00095) | -0.00009 (+0.00095) | -0.00009 (+0.00095) |

### R4 vs R7: small net population differences

R4 and R7 both used occupied-state integration up to a midgap cutoff.
For Vac11 responsive oxygen, R4 reported mean ΔN = -0.000340 e and
R7 reported +0.00009 e, a difference of approximately 0.00043 e.
The mean Δm remains nearly unchanged (-0.187530 versus -0.187500 μB).
R7 uses the fine-FFT-grid static pair, whereas R4 used the high-accuracy
relaxation outputs. Differences in source densities and numerical
integration implementation may contribute; their individual effects have
not been isolated. The sign of the small net population change is therefore
not established robustly. R7 values are used for the present analysis.

### A note on Bader FFT-grid sensitivity

The matched-grid Bader test (job 22904323: baseline 180×180×224 versus
fine 216×216×270 FFT grid) found a responsive-O mean ΔN difference of
0.00002 e and a site-level RMS difference of 0.00063 e between grids.
These results characterize Bader partitioning, not PAW orbital projections.
LORBIT=11 orbital projections have their own basis and numerical limitations.
The maximum R4 discrepancy of approximately 0.0059 μB between integrated
atomic PDOS moments and OUTCAR projected moments is a moment consistency
check, not a quantitative uncertainty bound on orbital populations.
No independent PDOS convergence bound for the small net ΔN is established.

### Total DOS normalization vs unscaled atomic PDOS

For the Vac11 relaxation DOSCAR files examined in R4, raw total integrated
DOS yielded 2.68 electrons and moments of +0.08 and -0.02 μB. Multiplying
only the total DOS and integrated DOS columns by 200 recovered 536 electrons
and moments of +16 and -4 μB, consistent with OUTCAR and weighted EIGENVAL.
The factor coincides with NSW=200 and KBLOCK=200, but its precise origin
has not been independently established.

Atomic PDOS was already correctly normalized: unscaled integrated atomic
moments agreed with OUTCAR projected moments, with maximum discrepancies
of 0.002883 and 0.005899 μB for the two relaxation states. Applying the
factor of 200 to atomic PDOS would be incorrect. R7 site-level populations
use unscaled atomic PDOS; the R4 total-DOS correction is not assumed to
apply to other datasets. Weighted EIGENVAL checks validate total electron
counts and spin moments independently, not atomic PDOS normalization by
themselves.

### Outstanding limitation

Full provenance verification of the vasprun.xml files underlying these
DOSCAR/EIGENVAL pairs (confirming, file-hash or run-metadata level, that
each DOSCAR/EIGENVAL pair originates from its intended source calculation and not from a stale or overwritten run directory) has not
been completed as a final step and is retained here as a limitation. The
physical results (electron count, moment, geometry-equality, and
responsive-site gates) are internally consistent with the expected run
identities, which is strong indirect evidence of correct provenance, but
an explicit file-level provenance check was not separately performed.

## Figure

**Figure X. Spin-selective redistribution of Fe 3d and O 2p electronic
populations following Fe magnetic reversal.** (a) Spin-resolved Fe 3d
projected density of states (PDOS) averaged over Fe13 and Fe16 in Vac11,
showing reversal of the dominant global spin-channel spectral weight.
(b) O 2p PDOS averaged over the 12 responsive oxygen sites. (c) O 2p PDOS
averaged over the remaining 24 oxygen sites. Blue and orange curves
represent the FIM reference and Fe13/Fe16-flipped configurations,
respectively. Each spectrum is independently aligned to its valence-band
maximum (VBM), and spin-down PDOS is plotted with a negative sign for
visualization. All PDOS values are normalized per atom within the
corresponding group. (d) Fixed-geometry spin-reversal and fixed-spin
geometry-change contributions to the occupied O 2p populations of
responsive oxygen sites in **Vac02**, relative to the FIM reference.
Population changes are obtained by integrating the atomic PDOS over the
full occupied energy range up to the midgap cutoff, rather than only over
the displayed spectral window in panels a-c. The opposing spin-channel
population changes and comparatively small net population changes
demonstrate pronounced spin-charge decoupling.

Files: `fig_pdos_spin_transfer.png`, `fig_pdos_spin_transfer.pdf`.

Note: the current rendered figure uses "Change in O 2p (states/site)".
Regenerate panel d with the label "Change in occupied O 2p population
(e/site)" before final manuscript submission. This figure edit remains
a follow-up and has not been performed here.

## Data files

- `figure.py` -- analysis and figure-generation script (validation gates,
  DOSCAR/EIGENVAL parsing, cutoff test, figure rendering).
- `figure_report.txt` -- full terminal output of the validated R7 run
  (gates, site-level statistics, cutoff test).
- `site_occupied_O2p.csv` -- per-site occupied O 2p populations (up, down,
  total, moment) for all seven comparisons in the table above.

## Provenance

Anvil job folder: `phase_VII_pdos_r7_figure` under
`04_jobs/na_extraction/x0611_single_vacancies/`. Zero new VASP jobs; read
analysis only of existing DOSCAR/EIGENVAL from `phase_IVH_high_accuracy_
relax_r1`, `phase_VII_vac11_grid_test_q25qbwdi` and `phase_A2_cross_
static_r1`. This document incorporates the R7 review corrections. Raw VASP files
and final-step XML provenance have not been independently verified.