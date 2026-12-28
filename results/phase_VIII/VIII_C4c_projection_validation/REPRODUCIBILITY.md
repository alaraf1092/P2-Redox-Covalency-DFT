# Reproducing the Phase VIII-C4c analysis

## Verified numerical synthesis

The portable synthesis package contains the processed
inputs, analysis code, reference results, environment
information and verification scripts.

The recorded environment used Python 3.11.17,
NumPy 2.4.6 and pandas 2.3.3.

## Running the synthesis

Start from the C4c5_verified_synthesis directory.

Use a fresh reproduction directory and an environment
matching the recorded dependencies.

    cd package
    sha256sum -c PACKAGE_SHA256SUMS
    sha256sum -c SOURCE_SHA256SUMS
    sha256sum -c OUTPUT_SHA256SUMS
    cd ..

    mkdir reproduction
    mkdir reproduction/results
    cp package/analyze_c4c5.py reproduction/
    cp -a package/inputs reproduction/

    cd reproduction
    python analyze_c4c5.py > results/C4c5_report.txt
    cd ..

    python package/verify_reproduction.py

## Recorded reproduction outcome

| Check | Result |
|---|---:|
| Numerical CSV files | 8 |
| Byte-identical CSV files | 8 |
| Maximum numerical difference | 0.0 |
| Site-level records | 810 |
| Group-level records | 90 |
| Mapping validation | Passed |
| Scientific consistency checks | Passed |

Exact byte-level reproduction was demonstrated in the
recorded environment. Different dependency versions may
change formatting or floating-point serialization.

## Upstream analysis

The upstream folders preserve the scripts and processed
tables used during the projection investigation.

| Stage | Script |
|---|---|
| C4c.2 | analyze_c4c.py |
| C4c.3 | analyze_c4c3.py |
| C4c.4A | analyze_c4c4a.py |
| C4c.4B | analyze_c4c4b.py |

Upstream XML parsing additionally requires lxml.

The raw VASP outputs are retained separately.
Reproducing the raw projection extraction requires
access to the matching source calculations.

The publication copies use relative source paths.

See [source path policy](provenance/SOURCE_PATH_POLICY.md).

## Integrity checks

Run the following command from the C4c publication root.

    sha256sum -c CURATED_DATA_SHA256SUMS

Each upstream stage also contains a dedicated curated
checksum manifest.

The original synthesis package retains its original
checksum manifests and recorded reproduction evidence.

## Scope of reproduction

The portable reproduction verifies the final numerical
synthesis from processed inputs. Full electronic structure
reproduction requires the original calculation inputs,
appropriate VASP access and independent computational runs.

## Provenance

- [Curation records](provenance/CURATION_RECORD.csv)
- [Curation summary](provenance/CURATION_SUMMARY.json)
- [Reproduction report](C4c5_verified_synthesis/package/REPRODUCTION_REPORT.txt)
- [Validation JSON](C4c5_verified_synthesis/package/results/C4c5_validation.json)
