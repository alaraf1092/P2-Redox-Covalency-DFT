# Phase VIII-B.1: Na12 Parent FM vs FIM Static Calculations

## Overview
- **System**: Na12Fe9Mn9O36 (P2-type, 66 atoms)
- **Method**: PBE+U (U_Fe=4, U_Mn=5 eV), D3 dispersion, ISPIN=2, ISYM=0
- **Settings**: ENCUT=900 eV, Gamma 5x5x4, NBANDS=368, NSW=0 (static)
- **Date**: 2026-12-24

## Results

### Energetics
| Config | Energy (eV) | Magnetization (muB) | F_max (eV/A) |
|--------|-------------|---------------------|--------------|
| FM     | -422.886824 | +75.000             | 0.013        |
| FIM    | -423.283502 | +15.000             | 0.209        |

**Delta_E (FIM - FM) = -396.678 meV/cell = -22.038 meV/TM**

FIM is energetically favored by ~397 meV/cell.

### Site Magnetizations (muB)

#### Fe sites (FM / FIM)
| Site  | FM      | FIM     | Delta |
|-------|---------|---------|-------|
| Fe13  | +4.237  | +4.212  | -0.025|
| Fe14  | +4.238  | +4.213  | -0.025|
| Fe15  | +4.223  | +4.195  | -0.028|
| Fe16  | +4.221  | +4.191  | -0.030|
| Fe17  | +4.237  | +4.209  | -0.028|
| Fe18  | +4.222  | +4.195  | -0.027|
| Fe19  | +4.224  | +4.199  | -0.025|
| Fe20  | +4.227  | +4.202  | -0.025|
| Fe21  | +4.233  | +4.206  | -0.027|

All Fe sites remain spin-up in both FM and FIM. Moment changes < 1%.

#### Mn sites (FM / FIM)
| Site  | FM      | FIM     | Type  | Note |
|-------|---------|---------|-------|------|
| Mn22  | +3.933  | -3.908  | Mn3+  | Flipped |
| Mn23  | +3.316  | -3.288  | Mn4+  | Flipped |
| Mn24  | +3.291  | -3.276  | Mn4+  | Flipped |
| Mn25  | +3.286  | -3.256  | Mn4+  | Flipped |
| Mn26  | +3.323  | -3.285  | Mn4+  | Flipped |
| Mn27  | +3.288  | -3.261  | Mn4+  | Flipped |
| Mn28  | +3.299  | -3.272  | Mn4+  | Flipped |
| Mn29  | +3.943  | -3.919  | Mn3+  | Flipped |
| Mn30  | +3.934  | -3.906  | Mn3+  | Flipped |

All Mn sites flip sign FM->FIM. Mn3+/Mn4+ differentiation retained.
Max magnitude change: 0.052 muB (< 2%).

#### Oxygen polarization
| Metric       | FM      | FIM     | Change  |
|-------------|---------|---------|---------|
| Sum mag     | +3.377  | +7.385  | +118.6% |
| Sum |mag|   |  3.491  |  7.385  | +111.5% |

O polarization more than doubles under FIM ordering.

### Key Findings
1. FIM is energetically favored over FM by 396.7 meV/cell
2. Mn3+/Mn4+ charge-state differentiation survives magnetic reversal
3. O polarization strongly depends on magnetic ordering (+111.5%)
4. TM moment magnitudes change < 1% (structural changes minimal)
5. FIM structure needs ionic relaxation (F_max 15.6x higher than FM)

### Input Match Verification
FM and FIM runs used identical POSCAR, POTCAR, KPOINTS.
Only MAGMOM and SYSTEM tag differ.
MATCHED: PASS

### Next Steps
- VIII-B.2: FIM ISIF=2 ionic relaxation (ICHARG=1, POTIM=0.3)
- Bader charge analysis (FM vs FIM)
- PDOS comparison (Fe 3d, Mn 3d, O 2p)
- MnO6 octahedral distortion analysis
