# P2 Vac11 figure assembly • Phase VIII-C4d.9

Open P2_C4d9_figures.pdf first. It contains a proposed order for five main figures and five supplementary figures. The panels directory contains standalone vector PDFs for layout. CAPTIONS.md contains the draft captions.

## Figure order

| Panel | Earlier figures | Purpose |
|---|---|---|
| M1 | F09, F10 | Layer stacking and the site of Na removal |
| M2 | F11, F12 | Matched octahedra, distances and distortion |
| M3 | F06 | Near-Fermi Mn and O projections |
| M4 | F13 | Framework and ligand Bader electron changes |
| M5 | F14 | Relaxed magnetic branches at the same composition |
| S1 | F01, F02 | Total and element-resolved densities of states |
| S2 | F03–F05 | Wider local spectra |
| S3 | F05, F06 and other-Mn data | Near-Fermi comparison with other sites |
| S4 | F07, F08 | Cell counts, moments and gaps |
| S5 | F15 | Precision and method comparisons |

## Reproduction

Extract the ZIP. In a fresh working copy, run these commands from the folder containing this file. The tested interpreter was Python 3.12.16 on Linux. Use a virtual environment if installing the recorded dependencies.

```
python verify.py
python -m pip install -r requirements.txt
python assemble.py
```

The first command checks the distributed bytes with the standard library. The assembly script replaces the generated files in this working copy. PDF identifiers and time stamps can change after a rebuild, so check the original manifest before rebuilding. Leave Python assertions enabled. No cluster access, VASP or VESTA installation is required.

The assembly uses the source PDFs under q/figures for F12–F15. It relabels the two F12 subpanels for M2. For a separate reconstruction of these four quantitative charts, run q/figures.py in a separate copy of q. Keep the original q/figures PDFs with their recorded checksums in the assembly folder. The el and q manifests describe their original archives. The top-level SHA256SUMS lists the files supplied here.

## Source record

- st comes from P2_F09_F10_F11_structural_figures.zip. It contains structure coordinates and VESTA views. The isolated F11 display models are for visualization only. The script uses the full .vasp coordinates and VESTA camera rotations to make vector drawings. M1 uses one selected Na layer and a translated periodic boundary for visual continuity. The dashed ring is a reference position. No atom is added. M2 uses nearest periodic oxygen images, parent oxygen numbers and common camera settings.
- el/data comes from P2_C4d7_manuscript_figures_r1.tar.gz. The processed spectra use each system’s own Fermi reference. The second spin channel is drawn below the origin. The original grids are retained.
- q comes from P2_F12-F15_reproducible.zip. The source tables and the original plotting script are included. C4a_band_edges.csv comes from results/phase_VIII/VIII_C4a_pdos in alaraf1092/P2-Redox-Covalency-DFT at 2bb4878d0d74e15c8086ab0876e625bfc2cf1b0f.
- Assembly checks cover source data hashes, the omitted Na site, Mn22 to Mn21 mapping, six matched oxygen identities, 18 distances, spectral normalization for the selected groups, and agreement of the three reported gaps with the band edges.

## Interpretation

The parent and extracted structures represent x = 12/18 and 11/18 in P2-NaₓFe₀.₅Mn₀.₅O₂. Only Vac11 is assessed. These calculations do not establish vacancy-site generality, independent oxygen redox, definitive ligand holes or a quantitative covalency mechanism. The comparison between relaxed branches also includes geometric changes.
