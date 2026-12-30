# Phase VIII-C4d · Vac11 quantitative figures

Run `python figures.py` with Python 3, NumPy, pandas and Matplotlib. The script reads data beside it, checks the source hashes and numerical relationships, and writes figures in PDF, SVG and 600 dpi PNG. The included PDFs are vector exports. The four-page review PDF combines them in figure order.

## Captions and scope

**F12. Local MnO₆ geometry.** The six oxygen sites are identified by one-based parent atom numbers. Mn22 maps to Mn21 after extraction. Each distance uses the nearest periodic image in the corresponding relaxed cell. Points are offset horizontally for visibility. Panel b shows 100 times the mean absolute value of (dᵢ / mean(d) − 1). Relative to the parent, this measure decreases by 91.64% in FIM and 91.75% in FLIP. The alternative mean of the squared deviations decreases by 99.32% and 99.34%, respectively. The two metrics have different definitions.

**F13. Bader electron redistribution.** Changes use the extracted structure minus the parent. Panel a sums over framework elements and excludes Na. Panel b compares the six parent Mn22 ligands with the other 30 oxygen sites. Horizontal offsets separate individual sites and the black lines mark arithmetic means. Bader populations depend on the partition and do not measure formal oxidation states or the fraction of oxygen redox.

**F14. Magnetic branch comparison.** Signed PAW-projected local moments from OUTCAR and Bader electron populations are differenced as FLIP minus FIM at fixed Na₁₁ composition. Indices are local to the Na₁₁ cell. Fe13 and Fe16 reverse sign with little change in absolute moment. Relaxation differences are included, so the comparison cannot isolate a purely magnetic effect.

**F15. Sensitivity of projected Mn d changes.** Values compare the mapped target site in each relaxed Vac11 branch with the parent. The spin observable is the difference of magnitudes. XML4 uses four-decimal projections and XML3 is a controlled reduction to three decimals. The five analyses share underlying calculations. Agreement on direction and ranking coexists with method-dependent magnitudes.

## Sources

The P2-Redox-Covalency-DFT repository checkpoint is 2bb4878d0d74e15c8086ab0876e625bfc2cf1b0f. Under results/phase_VIII, the mapping comes from VIII_C2_atomic_mapping/atomic_mapping.csv. The site table matches VIII_C4c_projection_validation/C4c5_verified_synthesis/package/results/C4c5_site_changes.csv. Both hashes match the synthesis manifests. The three relaxed structures and F11 tables are from the supplied structural archives. The script checks each structure against F11_source_provenance.csv and independently compares the six recalculated distances against the F11 table.

All conclusions are limited to the selected Vac11 configurations. Bond shortening, Bader changes and projected weights alone cannot establish independent oxygen redox or quantitative covalency.
