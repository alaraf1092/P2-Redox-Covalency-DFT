import os
import re
import subprocess
import sys
import numpy as np

ROOT, OUT = sys.argv[1:3]
JOBS = ROOT + "/04_jobs"
NA11 = JOBS + "/na_extraction/x0611_single_vacancies"
IVH = NA11 + "/phase_IVH_high_accuracy_relax_r1"
REPORT = []
N12, N11 = [12, 9, 9, 36], [11, 9, 9, 36]


def say(s=""):
    print(s)
    REPORT.append(s)


def incar(d):
    p = {}
    try:
        for line in open(d + "/INCAR", errors="replace"):
            for part in re.split(r"[#!]", line)[0].split(";"):
                if "=" in part:
                    k, v = part.split("=", 1)
                    p[k.strip().upper()] = " ".join(v.split())
    except OSError:
        pass
    return p


def kmesh(d):
    try:
        L = open(d + "/KPOINTS").read().split("\n")
        return f"{L[2].strip()[:1].upper()}{'x'.join(L[3].split()[:3])}"
    except (OSError, IndexError):
        return "?"


def structure(path):
    try:
        L = open(path).read().split("\n")
        s = float(L[1].split()[0])
        lat = s * np.array([l.split()[:3] for l in L[2:5]], dtype=float)
        n = [int(x) for x in L[6].split()]
        i = 8 if L[7].strip()[:1].lower() == "s" else 7
        x = np.array([l.split()[:3] for l in L[i + 1:i + 1 + sum(n)]], dtype=float)
        if L[i].strip()[:1].lower() in ("c", "k"):
            x = (x * s) @ np.linalg.inv(lat)
        return {"n": n, "lat": lat, "x": x % 1.0}
    except (OSError, ValueError, IndexError):
        return None


def same(a, b):
    if a is None or b is None or a["n"] != b["n"] or abs(a["lat"] - b["lat"]).max() > 1e-4:
        return False
    dx = a["x"] - b["x"]
    dx -= np.round(dx)
    return np.linalg.norm(dx @ a["lat"], axis=1).max() < 1e-3


def oszicar(d):
    n, e0, mag = 0, None, None
    for line in open(d + "/OSZICAR", errors="replace"):
        if " F=" in line:
            n += 1
            m = re.search(r"E0=\s*(\S+)", line)
            e0 = float(m.group(1)) if m else None
            m = re.search(r"mag=\s*(\S+)", line)
            mag = float(m.group(1)) if m else None
    return n, e0, mag


recs = []
for dp, dn, fn in os.walk(JOBS):
    if dp[len(JOBS):].count(os.sep) >= 6:
        dn[:] = []
    if "OSZICAR" in fn and os.path.getsize(dp + "/OSZICAR") > 0:
        st = structure(dp + "/POSCAR")
        if st and st["n"] in (N12, N11):
            inc = incar(dp)
            n, e0, mag = oszicar(dp)
            static = inc.get("NSW", "0").strip() in ("0", "") or inc.get("IBRION", "").strip() == "-1"
            v = re.search(r"Vac(\d\d)", dp)
            recs.append({"dir": os.path.relpath(dp, JOBS), "na": st["n"][0], "encut": inc.get("ENCUT", "?"),
                         "k": kmesh(dp), "type": "static" if static else "relax", "steps": n, "e0": e0,
                         "mag": mag, "vac": "Vac" + v.group(1) if v else "-", "magmom": inc.get("MAGMOM", "-")})
say(f"TRACE (read-only). Runs with OSZICAR under 04_jobs: Na12 {sum(r['na'] == 12 for r in recs)}, Na11 {sum(r['na'] == 11 for r in recs)}")

say("\nA. TOTAL-MOMENT CENSUS (rounded uB: number of runs)")
for na in (12, 11):
    cnt = {}
    for r in recs:
        if r["na"] == na and r["mag"] is not None:
            cnt[round(r["mag"])] = cnt.get(round(r["mag"]), 0) + 1
    say(f"  Na{na}: " + ", ".join(f"{m:+d}: {c}" for m, c in sorted(cnt.items())))
say("  Na12 runs that are NOT ferromagnetic (|mag| != 75):")
hits = [r for r in recs if r["na"] == 12 and r["mag"] is not None and round(abs(r["mag"])) != 75]
for r in hits:
    say(f"    {r['dir']} | ENCUT {r['encut']} | k {r['k']} | {r['type']} | steps {r['steps']} | E0 {r['e0']} | mag {r['mag']}")
if not hits:
    say("    none")

say("\nB. Na11 MAGNETIC-STATE COMPARISONS (same vacancy, same ENCUT, k-mesh and run type; lowest E0 per total moment)")
groups = {}
for r in recs:
    if r["na"] == 11 and r["mag"] is not None and r["e0"] is not None:
        g = groups.setdefault((r["encut"], r["k"], r["type"], r["vac"]), {})
        m = round(r["mag"])
        if m not in g or r["e0"] < g[m]["e0"]:
            g[m] = r
shown = 0
for (enc, k, typ, vac), g in sorted(groups.items()):
    if len(g) < 2:
        continue
    shown += 1
    emin = min(r["e0"] for r in g.values())
    say(f"  {vac} | ENCUT {enc} | k {k} | {typ}: " + "; ".join(
        f"mag {m:+d}: {1000 * (r['e0'] - emin):+.1f} meV ({r['dir']})" for m, r in sorted(g.items(), key=lambda t: t[1]["e0"])))
if not shown:
    say("  no group holds more than one total moment")
say("  Na11 total moments present per settings group (all vacancies):")
seen = {}
for r in recs:
    if r["na"] == 11 and r["mag"] is not None:
        seen.setdefault((r["encut"], r["k"], r["type"]), set()).add(round(r["mag"]))
for key, ms in sorted(seen.items()):
    say(f"    ENCUT {key[0]} | k {key[1]} | {key[2]}: {sorted(ms)}")

say("\nC. ORIGIN OF THE IV-H.2 STARTING STRUCTURES (exact match to any CONTCAR under x0611_single_vacancies)")
conts = []
for dp, dn, fn in os.walk(NA11):
    if dp[len(NA11):].count(os.sep) >= 5:
        dn[:] = []
    if "CONTCAR" in fn and os.path.getsize(dp + "/CONTCAR") > 0 and not dp.startswith(IVH):
        conts.append((os.path.relpath(dp, JOBS), structure(dp + "/CONTCAR")))
for v in ("Vac02", "Vac11"):
    for state in ("FIM_reference", "Fe13_Fe16_flip"):
        p = structure(f"{IVH}/{v}/{state}/POSCAR")
        src = [c for c, s in conts if same(p, s)]
        say(f"  IV-H.2 {v}/{state} POSCAR = CONTCAR of {src or 'none found'}")
        for c in src:
            r = next((r for r in recs if r["dir"] == c), None)
            if r:
                say(f"      that run: ENCUT {r['encut']} | k {r['k']} | {r['type']} | steps {r['steps']} | mag {r['mag']} | MAGMOM {r['magmom'][:80]}")

say("\nD. IV-H.2 REFERENCE JOB (Vac02 FIM): inputs and cost")
d = IVH + "/Vac02/FIM_reference"
say("  INCAR:")
for line in open(d + "/INCAR", errors="replace"):
    if line.strip():
        say("    " + line.rstrip())
say("  KPOINTS: " + " | ".join(l.strip() for l in open(d + "/KPOINTS").read().split("\n")[:5]))
ids = sorted({m.group(1) for f in os.listdir(d) for m in [re.match(r"slurm-(\d+)\.out", f)] if m})
for f in sorted(os.listdir(d)):
    if re.search(r"\.(slurm|sbatch|sh)$|^job|^submit", f) and os.path.getsize(d + "/" + f) < 100000:
        say(f"  job script {f}:")
        for line in open(d + "/" + f, errors="replace"):
            if line.startswith("#SBATCH") or re.search(r"\b(srun|mpirun|module load)\b", line):
                say("    " + line.rstrip())
total = 0.0
for j in ids:
    try:
        out = subprocess.run(["sacct", "-j", j, "-X", "-n", "-P", "--format=JobID,JobName,Elapsed,NNodes,NCPUS,State"],
                             capture_output=True, text=True, timeout=60).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        out = ""
    for row in out.split("\n"):
        if not row:
            continue
        jid, name, el, nn, nc, stt = row.split("|")
        dd, hms = (el.split("-") + [None])[:2] if "-" in el else ("0", el)
        h, m, s = [int(x) for x in hms.split(":")]
        hours = int(dd) * 24 + h + m / 60 + s / 3600
        total += hours * int(nc)
        say(f"  sacct {jid} {name}: elapsed {el}, nodes {nn}, cores {nc}, {stt}, core-hours {hours * int(nc):.0f}")
say(f"  ionic steps in this run: {next((r['steps'] for r in recs if r['dir'] == os.path.relpath(d, JOBS)), '?')}; core-hours total {total:.0f}")

open(OUT + "/trace_report.txt", "w").write("\n".join(REPORT) + "\n")
with open(OUT + "/runs_with_oszicar.csv", "w") as f:
    f.write("dir,Na,ENCUT,kmesh,type,ionic_steps,E0_eV,total_moment_uB,vacancy\n")
    for r in recs:
        f.write(f"{r['dir']},{r['na']},{r['encut']},{r['k']},{r['type']},{r['steps']},{r['e0']},{r['mag']},{r['vac']}\n")
say("\nTRACE FINISHED.")
