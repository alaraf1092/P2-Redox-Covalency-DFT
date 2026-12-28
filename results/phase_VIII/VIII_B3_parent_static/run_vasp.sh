#!/bin/bash
#SBATCH --job-name=P2_Na12_B3_R1
#SBATCH --account=nnt250008
#SBATCH --partition=shared
#SBATCH --nodes=1
#SBATCH --ntasks=16
#SBATCH --cpus-per-task=5
#SBATCH --mem=128G
#SBATCH --time=48:00:00
#SBATCH --output=slurm-%j.out
#SBATCH --error=slurm-%j.err
#SBATCH --export=ALL

set -euo pipefail
cd "$SLURM_SUBMIT_DIR"

echo "========== P2 B3 STATIC =========="
echo "Job: $SLURM_JOB_ID"
date
hostname

module --force purge
module load gcc/11.2.0 openmpi/4.1.6
module load intel-mkl/2020.4.304

export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1

VASP_BIN="$HOME/vasp/6.3.2/vasp.6.3.2/bin/vasp_std"

[[ -x "$VASP_BIN" ]] || {
    echo "VASP executable missing"
    exit 1
}

sha256sum -c INPUT_SHA256SUMS

[[ "$SLURM_NTASKS" -eq 16 ]]
[[ "$SLURM_CPUS_PER_TASK" -eq 5 ]]

echo "========== MPI PREFLIGHT =========="

RANKS=$(srun --ntasks=16 --cpus-per-task=5 \
    /bin/bash -c 'echo "$SLURM_PROCID"' | sort -n)

[[ "$RANKS" == "$(seq 0 15)" ]] || {
    echo "MPI preflight failed"
    exit 1
}

echo "MPI preflight PASS"

echo "========== VASP EXECUTION =========="

srun --ntasks=16 --cpus-per-task=5 \
     --cpu-bind=cores "$VASP_BIN"

echo "========== VASP FINISHED =========="
date

if [[ -s OUTCAR ]]; then
    grep -E \
    'reached required accuracy|General timing and accounting|free  energy   TOTEN' \
    OUTCAR | tail -10
fi

echo "========== OUTPUT FILES =========="

ls -lh OUTCAR OSZICAR CHGCAR WAVECAR \
    vasprun.xml DOSCAR EIGENVAL PROCAR 2>/dev/null || true

# Separate final output provenance
FILES=()

for F in OUTCAR OSZICAR CHGCAR WAVECAR CONTCAR \
         vasprun.xml DOSCAR EIGENVAL PROCAR \
         AECCAR0 AECCAR1 AECCAR2; do
    [[ -s "$F" ]] && FILES+=("$F")
done

if [[ ${#FILES[@]} -gt 0 ]]; then
    sha256sum "${FILES[@]}" > OUTPUT_SHA256SUMS
    sha256sum -c OUTPUT_SHA256SUMS
fi

echo "B3 execution finished."
