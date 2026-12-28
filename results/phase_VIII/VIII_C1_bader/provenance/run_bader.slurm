#!/bin/bash
#SBATCH --job-name=P2_C1_BADER
#SBATCH --account=nnt250008
#SBATCH --partition=shared
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=32G
#SBATCH --time=04:00:00
#SBATCH --output=slurm-%j.out
#SBATCH --error=slurm-%j.err

set -euo pipefail

cd "$SLURM_SUBMIT_DIR"
source ./tools.sh

export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1

echo "========== MATCHED BADER ANALYSIS =========="
date
hostname

while IFS=$'\t' read -r NAME SRC; do

    echo
    echo "=================================================="
    echo "SYSTEM: $NAME"
    echo "=================================================="

    (
        cd "$NAME"

        sha256sum CHGCAR AECCAR0 AECCAR2 POSCAR POTCAR \
            > SOURCE_SHA256SUMS

        echo "Generating all-electron reference"

        "$CHGSUM" AECCAR0 AECCAR2 \
            > chgsum.log 2>&1

        [[ -s CHGCAR_sum ]] || {
            echo "CHGCAR_sum generation failed"
            cat chgsum.log
            exit 1
        }

        echo "Running Bader partitioning"

        "$BADER" CHGCAR -ref CHGCAR_sum \
            > bader.log 2>&1

        [[ -s ACF.dat ]] || {
            echo "ACF.dat missing"
            cat bader.log
            exit 1
        }

        echo "========== BADER SUMMARY =========="

        tail -12 bader.log
        tail -6 ACF.dat

        python3 - <<'PY'
from pathlib import Path
import re
import math

pos = Path("POSCAR").read_text().splitlines()
species = pos[5].split()
counts = list(map(int,pos[6].split()))

out = Path("OUTCAR").read_text(errors="replace")
nelect = float(re.findall(
    r"NELECT\s*=\s*([\d.]+)",out
)[-1])

acf = Path("ACF.dat").read_text()
rows = []

for line in acf.splitlines():
    f = line.split()
    if len(f)>=7 and f[0].isdigit():
        rows.append((int(f[0]),float(f[4])))

if len(rows)!=sum(counts):
    raise SystemExit("Incorrect atom count in ACF.dat")

if [i for i,q in rows]!=list(range(1,sum(counts)+1)):
    raise SystemExit("Unexpected atom ordering")

if not all(math.isfinite(q) for i,q in rows):
    raise SystemExit("Invalid Bader populations")

vac = re.search(
    r"VACUUM CHARGE:\s*([+\-\d.Ee]+)",acf
)

if not vac:
    raise SystemExit("Vacuum charge not reported")

vacuum = float(vac.group(1))
total = sum(q for i,q in rows)
residual = total + vacuum - nelect

print("Species:",species)
print("Counts:",counts)
print("NELECT:",nelect)
print("Bader electron sum:",round(total,8))
print("Vacuum charge:",vacuum)
print("Charge residual:",round(residual,8))

if abs(residual)>0.01:
    raise SystemExit("Charge conservation requires review")

print("Charge conservation PASS")

start = 0

for element,n in zip(species,counts):
    vals = [q for i,q in rows[start:start+n]]

    print(
        element,
        "mean electron population =",round(sum(vals)/n,6),
        "total =",round(sum(vals),6)
    )

    start += n

PY

        sha256sum ACF.dat bader.log chgsum.log CHGCAR_sum \
            > OUTPUT_SHA256SUMS

        sha256sum -c OUTPUT_SHA256SUMS

        echo "$NAME BADER COMPLETE"
    )

done < sources.tsv

echo
echo "========== ALL THREE SYSTEMS COMPLETE =========="
date
