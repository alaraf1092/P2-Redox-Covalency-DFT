# Source path portability

The publication copies use relative source locations.

Three sources.tsv files and the original C4c.2 report
received path-only substitutions.

The numerical values, orbital projections and
scientific analysis scripts remain unchanged.

The original and curated SHA-256 checksums are
recorded in CURATION_RECORD.csv.

Raw VASP outputs are retained separately.

To repeat upstream extraction, provide the required
calculation outputs in the following directories
relative to the C4c publication root.

    raw_inputs/Na12_FIM/
    raw_inputs/Na11_Vac11_FIM/
    raw_inputs/Na11_Vac11_FLIP/

Run each upstream script from its own stage directory.

The verified synthesis package reproduces the final
numerical analysis directly from processed inputs.

The compressed research archive is preserved outside
the Git repository. Its checksum is recorded in the
curation summary.
