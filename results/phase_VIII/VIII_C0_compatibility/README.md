# Phase VIII-C0: Matched computational settings

This record documents the three selected electronic
references used in the subsequent analyses.

| System | TOTEN (eV) | NELECT | NBANDS |
|---|---:|---:|---:|
| Na12 FIM | -423.30222521 | 543 | 368 |
| Na11 Vac11 FIM | -418.88940842 | 536 | 336 |
| Na11 Vac11 FLIP | -418.93832353 | 536 | 336 |

Shared effective parameters:

- ENCUT = 900 eV.
- Gamma-centered 5 x 5 x 4 mesh.
- NKPTS = 51.
- ISPIN = 2.
- ISMEAR = 0.
- SIGMA = 0.05 eV.
- Fine FFT grid = 216 x 216 x 270.
- Identical POTCAR SHA256.

The selected Na11 FLIP configuration is lower in
energy than Na11 FIM by 48.91511 meV per cell.

This comparison involves separately relaxed
configurations and is not a fixed-geometry spin
energy decomposition.

The Na12 and Na11 absolute energies cannot be
interpreted directly as an extraction voltage
without an appropriate sodium reference.

See effective_settings.csv and the archived
INCAR and KPOINTS files.

This is the matched-system compatibility record,
not a complete inventory of all earlier vacancy
candidate calculations.
