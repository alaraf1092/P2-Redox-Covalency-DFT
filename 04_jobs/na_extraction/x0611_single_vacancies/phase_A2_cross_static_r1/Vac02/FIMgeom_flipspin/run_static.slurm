#!/bin/bash
#SBATCH --job-name=N611_V02_FIMg_flipS
#SBATCH --account=nnt250008
#SBATCH --partition=shared
#SBATCH --nodes=1
#SBATCH --ntasks=16
#SBATCH --cpus-per-task=4
#SBATCH --mem=96G
#SBATCH --time=06:00:00
#SBATCH --output=slurm-%j.out
#SBATCH --error=slurm-%j.err

set -euo pipefail
RUN_DIR="/anvil/projects/x-nnt250008/P2_Redox_Covalency/04_jobs/na_extraction/x0611_single_vacancies/phase_A2_cross_static_r1/Vac02/FIMgeom_flipspin"
cd "$RUN_DIR"
[[ "$(pwd -P)" == "$(readlink -f "$RUN_DIR")" ]] || exit 91
sha256sum -c SHA256SUMS.input || exit 92

module --force purge
module load gcc/11.2.0
module load openmpi/4.1.6
module load intel-mkl/2020.4.304

VASP_BIN="$HOME/vasp/6.3.2/vasp.6.3.2/bin/vasp_std"
[[ -x "$VASP_BIN" ]] || exit 93
[[ "${SLURM_NTASKS:-0}" == "16" ]] || exit 94
[[ "${SLURM_CPUS_PER_TASK:-0}" == "4" ]] || exit 95

export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export MKL_DYNAMIC=FALSE

srun --nodes=1 --ntasks=16 --cpus-per-task=4 --cpu-bind=cores --kill-on-bad-exit=1 "$VASP_BIN"
echo "PASS: VASP launcher returned success"
