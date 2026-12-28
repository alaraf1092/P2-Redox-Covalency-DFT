# Phase VIII-C4a: Matched orbital-resolved PDOS

## Objective

Quantify orbital-resolved electronic reconstruction
accompanying Na extraction and magnetic-branch changes.

## Method

Spin-resolved DOSCAR projections are grouped into:

- Candidate Mn 3d.
- Remaining Mn 3d.
- Fe 3d.
- Six candidate ligand O 2p.
- Remaining O 2p.
- All O 2p.

Band edges are obtained from the corresponding
EIGENVAL data.

Occupied and band-edge spectral weights are integrated
using independently referenced energy windows.

## Results

| System | Calculated gap (eV) |
|---|---:|
| Na12 FIM | 0.833668 |
| Na11 Vac11 FIM | 0.373552 |
| Na11 Vac11 FLIP | 0.477700 |

These are sampled DFT+U Kohn-Sham gaps, not
experimental optical gaps.

The candidate Mn shows a strong redistribution of
valence-edge and conduction-edge projected weight.

The coordinated oxygen group also exhibits a
concentrated occupied O 2p spectral response.

See the archived group integrals, atomic integrals,
band-edge table and compressed spectra for exact values.

## Limitations

PAW-projected orbital weights are projector-dependent
and do not constitute uniquely defined orbital charges.

Band-edge windows are referenced independently and
must not be interpreted as absolute energy alignment.

Global Cartesian d projections do not uniquely
identify local octahedral eg and t2g populations.

The original analysis script requires the raw HPC
DOSCAR, EIGENVAL and associated source files.

The archived NPZ spectra support independent
postprocessing without distributing those raw files.
