import sys
from itertools import islice
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
B, OUT = sys.argv[1:3]
REL = B + "/phase_IVH_high_accuracy_relax_r1/"
GT = B + "/phase_VII_vac11_grid_test_q25qbwdi/Vac11/"
A2 = B + "/phase_A2_cross_static_r1/Vac02/"
# name: (folder, structure file, expected total moment, sign of Fe13/Fe16)
CASES = {"V11 FIM": (GT + "FIM_reference/baseline_180_180_224", "POSCAR", 16, 1),
         "V11 flip": (GT + "Fe13_Fe16_flip/baseline_180_180_224", "POSCAR", -4, -1),
         "Q1 FIM geom, FIM spin": (REL + "Vac02/FIM_reference", "CONTCAR", 16, 1),
         "Q2 flip geom, flip spin": (REL + "Vac02/Fe13_Fe16_flip", "CONTCAR", -4, -1),
         "Q3 FIM geom, flip spin": (A2 + "FIMgeom_flipspin", "POSCAR", -4, -1),
         "Q4 flip geom, FIM spin": (A2 + "flipgeom_FIMspin", "POSCAR", 16, 1)}
R = np.array([32, 33, 34, 35, 37, 38, 48, 50, 51, 52, 53, 56]) - 1
O = np.arange(29, 65)
Oth = np.array([i for i in O if i not in set(R)])
FE = np.array([12, 15])
CUTS = (0.4, 0.5, 0.6)

def stop(msg):
    sys.exit("STOP: " + msg)

def structure(path):
    L = open(path).read().split("\n")
    lat = float(L[1]) * np.array([l.split()[:3] for l in L[2:5]], dtype=float)
    if L[5].split() != ["Na", "Fe", "Mn", "O"] or L[6].split() != ["11", "9", "9", "36"] or L[7].strip()[:1].lower() != "d":
        stop("unexpected structure header in " + path)
    return lat, np.array([l.split()[:3] for l in L[8:73]], dtype=float)

def load(name):
    d, sf, mom, sign = CASES[name]
    with open(d + "/DOSCAR") as f:
        h = [next(f) for _ in range(6)]
        t = h[5].split()
        emax, emin, n = float(t[0]), float(t[1]), int(t[2])
        def block(nc):
            a = np.array("".join(islice(f, n)).split(), dtype=float)
            if a.size != n * nc:
                stop(f"unexpected DOSCAR block in {d}")
            return a.reshape(n, nc)
        tot = block(5)
        p, dd, m = np.empty((65, 2, n)), np.empty((65, 2, n)), np.empty((65, n))
        for i in range(65):
            next(f)
            b = block(19)[:, 1:]
            for s in (0, 1):
                c = b[:, s::2]
                p[i, s], dd[i, s] = c[:, 1:4].sum(1), c[:, 4:9].sum(1)
            m[i] = b[:, 0::2].sum(1) - b[:, 1::2].sum(1)
    E = emin + (emax - emin) * np.arange(n) / (n - 1)
    if abs(E - tot[:, 0]).max() > 0.002:
        stop(f"energy grid mismatch in {d}")
    L = open(d + "/EIGENVAL").read().split("\n")
    _, nk, nb = (int(x) for x in L[5].split())
    wk = np.array([L[7 + k * (nb + 2)].split()[3] for k in range(nk)], dtype=float)
    e = np.array([[L[8 + k * (nb + 2) + b].split() for b in range(nb)] for k in range(nk)], dtype=float)
    if not (e[:, :, 0] == np.arange(1, nb + 1)).all() or abs(wk.sum() - 1) > 1e-4:
        stop(f"EIGENVAL band numbering or k-weights wrong in {d}")
    occ = e[:, :, 3:5]
    ne, nm = (occ.sum((1, 2)) * wk).sum(), ((occ[:, :, 0] - occ[:, :, 1]).sum(1) * wk).sum()
    o = occ > 0.5
    vbm, cbm = e[:, :, 1:3][o].max(), e[:, :, 1:3][~o].min()
    q = {}
    for c in CUTS:
        v = E <= vbm + c * (cbm - vbm)
        q[c] = p[:, :, v].sum(2) * (E[1] - E[0])
    v = E <= 0.5 * (vbm + cbm)
    m = m[:, v].sum(1) * (E[1] - E[0])
    print(f"  {name:24s} electrons {ne:.4f}  moment {nm:+.4f}  gap {cbm - vbm:.3f} eV  Fe13 {m[12]:+.3f}  Fe16 {m[15]:+.3f}")
    if abs(ne - 536) > 0.01 or abs(nm - mom) > 0.01 or min(sign * m[FE]) < 4.0 or ((occ > 0.01) & (occ < 0.99)).any():
        stop("electron, spin or occupation gate failed for " + name)
    return {"E": E - vbm, "p": p, "d": dd, "q": q, "m": m, "x": structure(d + "/" + sf)}

print("GATES (EIGENVAL with k-weights; Fe moments from PDOS)")
D = {k: load(k) for k in CASES}
Q1, Q2, Q3, Q4 = [k for k in CASES if k[0] == "Q"]
for a, b in ((Q1, Q3), (Q2, Q4)):
    (la, xa), (lb, xb) = D[a]["x"], D[b]["x"]
    dx = xa - xb
    u = np.linalg.norm((dx - np.round(dx)) @ la, axis=1).max()
    print(f"  same geometry, {a[:2]} and {b[:2]}: max lattice diff {abs(la - lb).max():.2e} A, max atom shift {u:.2e} A")
    if max(u, abs(la - lb).max()) > 1e-4:
        stop("fixed-geometry pair does not share one geometry")
for n, a, b in (("Vac11", "V11 FIM", "V11 flip"), ("Vac02", Q1, Q2)):
    dm = D[b]["m"][O] - D[a]["m"][O]
    top = set(O[np.argsort(-abs(dm))[:12]])
    print(f"  {n}: 12 largest |dm| in its own data = responsive list: {top == set(R)}")
    if top != set(R):
        stop("responsive list not confirmed for " + n)

PAIRS = [("Vac11 total", "V11 FIM", "V11 flip"), ("Vac02 total Q2-Q1", Q1, Q2),
         ("Vac02 spin Q3-Q1 (FIM geom)", Q1, Q3), ("Vac02 spin Q2-Q4 (flip geom)", Q4, Q2),
         ("Vac02 geometry Q4-Q1 (FIM spin)", Q1, Q4), ("Vac02 geometry Q2-Q3 (flip spin)", Q3, Q2)]
C = {n: {c: D[b]["q"][c] - D[a]["q"][c] for c in CUTS} for n, a, b in PAIRS}
C["Vac02 interaction Q2-Q3-Q4+Q1"] = {c: D[Q2]["q"][c] - D[Q3]["q"][c] - D[Q4]["q"][c] + D[Q1]["q"][c] for c in CUTS}
print("\nOCCUPIED O 2p PER SITE (midgap cutoff; dN = up + down, dm = up - down)")
print(f"{'':34s}{'group':9s}|{'dN mean':>9s}{'mean||':>8s}{'rms':>8s}{'max||':>8s} |{'dm mean':>9s}{'mean||':>8s}{'rms':>8s}{'max||':>8s}")
rows = ["comparison,site,responsive,d_up,d_down,d_total,d_moment"]
f4 = lambda v: f"{v.mean():+9.4f}{abs(v).mean():8.4f}{np.sqrt((v ** 2).mean()):8.4f}{abs(v).max():8.4f}"
for n in C:
    q = C[n][0.5]
    for g, i in (("resp 12", R), ("other 24", Oth)):
        print(f"{n:34s}{g:9s}|{f4(q[i].sum(1))} |{f4(q[i, 0] - q[i, 1])}")
    rows += [f"{n},O{i + 1},{int(i in set(R))},{q[i, 0]:.6f},{q[i, 1]:.6f},{q[i].sum():.6f},{q[i, 0] - q[i, 1]:.6f}" for i in O]
open(OUT + "/site_occupied_O2p.csv", "w").write("\n".join(rows) + "\n")
print("\nCUTOFF TEST: responsive O mean dN (dm) with the cutoff at 40, 50 and 60% of the gap")
for n in C:
    print(f"{n:34s}" + "".join(f"  {C[n][c][R].sum(1).mean():+.5f} ({(C[n][c][R, 0] - C[n][c][R, 1]).mean():+.5f})" for c in CUTS))

C1, C2, INK, MUT = "#2a78d6", "#eb6834", "#0b0b0b", "#52514e"
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"], "font.size": 8,
                     "axes.edgecolor": MUT, "axes.linewidth": 0.6, "xtick.color": MUT, "ytick.color": MUT, "text.color": INK,
                     "axes.labelcolor": INK, "axes.spines.top": False, "axes.spines.right": False, "pdf.fonttype": 42})
fig, ax = plt.subplots(2, 2, figsize=(7.2, 5.2), constrained_layout=True)
for x, t, i, l in ((ax[0, 0], "a  Vac11: Fe13 and Fe16 3d", FE, "d"), (ax[0, 1], "b  Vac11: responsive O 2p (12 sites)", R, "p"),
                   (ax[1, 0], "c  Vac11: other O 2p (24 sites)", Oth, "p")):
    for c, col, lab, z in ((D["V11 FIM"], C1, "FIM reference", 2), (D["V11 flip"], C2, "Fe13/Fe16 flipped", 3)):
        v = (c["E"] > -8) & (c["E"] < 5)
        y = c[l][i].mean(0)[:, v]
        x.plot(c["E"][v], y[0], color=col, lw=1.1, label=lab, zorder=z)
        x.plot(c["E"][v], -y[1], color=col, lw=1.1, zorder=z)
    x.axhline(0, color=MUT, lw=0.6)
    x.axvline(0, color=MUT, lw=0.6, ls=(0, (3, 3)))
    x.set(xlim=(-8, 5), xlabel="Energy relative to VBM (eV)", ylabel="PDOS (states/eV per atom)")
    x.set_title(t, loc="left", fontsize=8.5, fontweight="bold")
    x.yaxis.set_major_formatter(lambda v, _: f"{abs(v):g}")
    x.text(0.015, 0.97, "spin up", color=MUT, va="top", transform=x.transAxes)
    x.text(0.015, 0.03, "spin down", color=MUT, va="bottom", transform=x.transAxes)
for group in ((ax[0, 0],), (ax[0, 1], ax[1, 0])):
    top = 1.15 * max(abs(v) for x in group for v in x.dataLim.intervaly)
    for x in group:
        x.set_ylim(-top, top)
x = ax[1, 1]
for off, n, col, lab in ((-0.19, "Vac02 spin Q3-Q1 (FIM geom)", "#1baf7a", "Spin reversed, geometry fixed"),
                         (0.19, "Vac02 geometry Q4-Q1 (FIM spin)", "#4a3aa7", "Geometry changed, spin fixed")):
    q = C[n][0.5][R].mean(0)
    v = [q[0], q[1], q.sum()]
    x.bar(np.arange(3) + off, v, 0.34, color=col, label=lab)
    for j, y in enumerate(v):
        x.annotate(f"{y:+.4f}".replace("-", "\u2212"), (j + off, y), (0, 3 if y >= 0 else -3), textcoords="offset points",
                   ha="center", va="bottom" if y >= 0 else "top", fontsize=6.5)
x.axhline(0, color=MUT, lw=0.6)
x.set_xticks(range(3), ["spin up", "spin down", "net (up + down)"])
x.set(ylim=(-0.125, 0.19), ylabel="Change in O 2p (states/site)")
x.set_title("d  Vac02: spin and geometry separated", loc="left", fontsize=8.5, fontweight="bold")
x.legend(frameon=False, fontsize=7, loc="upper left")
h, lab = ax[0, 0].get_legend_handles_labels()
fig.legend(h, lab, loc="outside upper center", ncol=2, frameon=False)
fig.savefig(OUT + "/fig_pdos_spin_transfer.png", dpi=300)
fig.savefig(OUT + "/fig_pdos_spin_transfer.pdf")
print("\nALL GATES PASSED. Saved fig_pdos_spin_transfer.png and .pdf")
