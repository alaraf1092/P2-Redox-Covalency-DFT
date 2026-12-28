#!/bin/bash
#SBATCH --job-name=P2_Na12_FIM_R3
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

echo "============================================================"
echo "PHASE VIII-B2 R3: Na12 FIM RELAXATION"
echo "Job ID: $SLURM_JOB_ID"
echo "Started: $(date)"
echo "Directory: $(pwd)"
echo "Node: $(hostname)"
echo "============================================================"

module --force purge
module load gcc/11.2.0 openmpi/4.1.6
module load intel-mkl/2020.4.304

export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1

VASP_BIN="$HOME/vasp/6.3.2/vasp.6.3.2/bin/vasp_std"

if [[ ! -x "$VASP_BIN" ]]; then
    echo "ERROR: VASP executable unavailable."
    exit 1
fi

echo
echo "===== INPUT INTEGRITY ====="

sha256sum -c INPUT_SHA256SUMS

echo
echo "===== RESOURCE CONFIGURATION ====="

echo "MPI ranks: $SLURM_NTASKS"
echo "CPUs per task: $SLURM_CPUS_PER_TASK"
echo "OMP threads: $OMP_NUM_THREADS"
echo "MKL threads: $MKL_NUM_THREADS"
echo "Memory per node: ${SLURM_MEM_PER_NODE:-unknown} MB"

if [[ "$SLURM_NTASKS" -ne 16 ]]; then
    echo "ERROR: Unexpected MPI rank count."
    exit 1
fi

if [[ "$SLURM_CPUS_PER_TASK" -ne 5 ]]; then
    echo "ERROR: Unexpected CPUs per task."
    exit 1
fi

SRUN_ARGS=(
    --ntasks=16
    --cpus-per-task=5
    --cpu-bind=cores
)

echo
echo "===== MPI LAUNCH PREFLIGHT ====="

RANKS=$(
    srun "${SRUN_ARGS[@]}" /bin/bash -c \
        'printf "%s\n" "$SLURM_PROCID"' |
    sort -n
)

if [[ "$RANKS" != "$(seq 0 15)" ]]; then
    echo "ERROR: MPI rank preflight failed."
    exit 1
fi

echo "MPI rank preflight: PASS"

echo
echo "===== VASP EXECUTION ====="

set +e
srun "${SRUN_ARGS[@]}" "$VASP_BIN"
RC=$?
set -e

echo
echo "===== EXECUTION SUMMARY ====="
echo "VASP exit code: $RC"
echo "Finished: $(date)"

if [[ "$RC" -ne 0 ]]; then
    echo "ERROR: VASP execution failed."
    exit "$RC"
fi

if [[ -s OUTCAR ]]; then
    grep -E \
        'reached required accuracy|General timing and accounting' \
        OUTCAR | tail -n 5 || true
fi

if [[ -s OSZICAR ]]; then
    echo
    echo "Final OSZICAR:"
    tail -n 10 OSZICAR
fi

echo
echo "===== OUTPUT FILES ====="

ls -lh OUTCAR OSZICAR CONTCAR CHGCAR WAVECAR \
    2>/dev/null || true

echo "VASP execution completed."

