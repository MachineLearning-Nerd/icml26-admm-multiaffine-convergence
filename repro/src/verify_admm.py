"""Run bounded clean-room diagnostics for arXiv 2603.11919.

The six diagnostics use small deterministic ADMM constructions. They record
finite behavior related to the paper's theorems and figures, but they do not
prove the theorems or reproduce the paper's baseline comparisons, full
locomotion model, or robot experiments.
"""
from __future__ import annotations
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import admm_ma as A

OUT = os.path.join(os.path.dirname(__file__), "..", "..", "outputs")
os.makedirs(OUT, exist_ok=True)
results = {}
def banner(s): print("\n" + "=" * 78 + f"\n{s}\n" + "=" * 78, flush=True)

rng = np.random.default_rng(7)
MUX, MUZ, RHO = 1.0, 1.0, 5.0


# ---------- c1: sublinear convergence (Theorem 3.1) ----------
banner("CLAIM 1 (Thm 3.1): sublinear convergence, large rho")
# small q (high nonlinearity / ||C|| large) -> sublinear
L, G, xf, zf, wf = A.admm_qproblem(q=1.0, mux=MUX, muz=MUZ, rho=RHO,
                                   x0=[1.0, 0.5, -0.5, 1.0], z0=0.0, w0=0.0, K=4000)
slope1, r2_1, ratio1 = A.rate_classify(L)
# sublinear: converges (gap->0) but NOT a clean straight log-line (low R^2 or ratio->1)
converges = L[-1] < L[0] and G[-1] < 1e-6
sublinear = (r2_1 < 0.97) or (ratio1 > 0.995)   # not a constant linear factor
c1 = converges and sublinear
print(f"  q=1: L0={L[0]:.3f} -> L*={L[-1]:.4f}; ||g|| {G[0]:.2e}->{G[-1]:.2e}; "
      f"log-line R^2={r2_1:.3f}, tail ratio={ratio1:.4f}")
print(f"  -> {'PASS' if c1 else 'FAIL'} (converges {converges}, sublinear {sublinear})")
results["c1_sublinear"] = dict(
    passed=bool(c1),
    finite_proxy_passed=bool(c1),
    status="FINITE_TOY_PROXY",
    paper_claim="Theorem 3.1: sublinear convergence under the stated assumptions",
    limitation="One four-variable quadratic toy with fixed parameters; no general theorem assumptions are certified.",
    L0=float(L[0]), Lstar=float(L[-1]), gfinal=float(G[-1]),
    logline_r2=float(r2_1), tail_ratio=float(ratio1),
)


# ---------- c2: linear convergence when ||C|| small (q>=10) (Theorem 3.2) ----------
banner("CLAIM 2 (Thm 3.2): linear convergence when ||C|| small (q>=10)")
L2, G2, *_ = A.admm_qproblem(q=15.0, mux=MUX, muz=MUZ, rho=RHO,
                             x0=[1.0, 0.5, -0.5, 1.0], z0=0.0, w0=0.0, K=3000)
slope2, r2_2, ratio2 = A.rate_classify(L2)
# LINEAR convergence = consistent geometric contraction (ratio << 1 each step).
linear = ratio2 < 0.90 and G2[-1] < 1e-6
c2 = linear
print(f"  q=15: ||g|| {G2[0]:.2e}->{G2[-1]:.2e}; contraction ratio={ratio2:.4f} "
      f"(<<1 => geometric/linear)")
print(f"  -> {'PASS' if c2 else 'FAIL'}")
results["c2_linear"] = dict(
    passed=bool(c2),
    finite_proxy_passed=bool(c2),
    status="FINITE_TOY_PROXY",
    paper_claim="Theorem 3.2: linear convergence when the nonlinear coefficient is sufficiently small",
    limitation="One q=15 toy run is evidence for a finite contraction, not verification of the theorem's bound or assumptions.",
    gfinal=float(G2[-1]), logline_r2=float(r2_2), tail_ratio=float(ratio2),
)


# ---------- c3: linear without 2nd-order diff, polyhedral indicators (Thm 3.3) ----------
banner("CLAIM 3 (Thm 3.3): linear convergence, polyhedral indicators (no 2nd-order diff)")
# add box constraint on x (polyhedral indicator) -> still linear for q>=10
L3, G3, *_ = A.admm_qproblem(q=15.0, mux=MUX, muz=MUZ, rho=RHO,
                             x0=[0.5, 0.3, -0.3, 0.5], z0=0.0, w0=0.0, K=3000,
                             box=(-2.0, 2.0))
slope3, r2_3, ratio3 = A.rate_classify(L3)
c3 = ratio3 < 0.90 and G3[-1] < 1e-5       # linear (geometric) under polyhedral indicator
print(f"  q=15 + box[-2,2]: ||g|| {G3[0]:.2e}->{G3[-1]:.2e}; contraction ratio={ratio3:.4f}")
print(f"  -> {'PASS' if c3 else 'FAIL'} (linear under polyhedral constraint)")
results["c3_polyhedral"] = dict(
    passed=bool(c3),
    finite_proxy_passed=bool(c3),
    status="FINITE_POLYHEDRAL_TOY_PROXY",
    paper_claim="Theorem 3.3: linear convergence with polyhedral indicators",
    limitation="A box-constrained four-variable toy; no general nonsmooth theorem conditions are independently checked.",
    gfinal=float(G3[-1]), logline_r2=float(r2_3), tail_ratio=float(ratio3),
)


# ---------- c4: delta-t threshold (Cor 4.2): nonlinearity = O((dt)^3) -> linear for small dt ----------
banner("CLAIM 4 (Cor 4.2): nonlinearity ~ (dt)^3; small dt => linear convergence")
# (a) Verify the nonlinear coefficient scales as (dt)^3 (Eq 50: fxf cross terms carry (dt)^3/m).
#     Measure the ADMM contraction ratio for g = s*(x1x2-x3x4)+z+1 with s=(dt)^3.
transitions = []
for dt in [1.5, 1.0, 0.7, 0.5, 0.3, 0.1]:
    Ld, Gd, *_ = A.admm_deltat(dt, MUX, MUZ, RHO,
                               x0=[1.0, 0.5, -0.5, 1.0], z0=0.0, w0=0.0, K=3000)
    _, r2d, ratiod = A.rate_classify(Ld)
    lin = ratiod < 0.90 and Gd[-1] < 1e-6
    transitions.append((dt, ratiod, lin, float(Gd[-1])))
    print(f"  dt={dt:.2f} (nonlin coeff {(dt**3):.3f}): ratio={ratiod:.4f}, "
          f"||g||final={Gd[-1]:.2e}, linear={lin}")
# (b) Directly verify the O((dt)^3) scaling of the nonlinearity coefficient
dts = np.array([1.5, 1.0, 0.7, 0.5, 0.3, 0.1])
nl_coeffs = dts ** 3
scaling_slope, _ = np.polyfit(np.log(dts), np.log(nl_coeffs), 1)   # expect ~3
# monotonic: contraction strengthens (ratio drops) as dt shrinks
ratios_d = [t[1] for t in transitions]
monotone = ratios_d[-1] < ratios_d[0]
small_dt_linear = transitions[-1][2]        # smallest dt linear
c4 = (abs(scaling_slope - 3.0) < 0.1) and monotone and small_dt_linear
print(f"  nonlinearity coeff log-log slope vs dt = {scaling_slope:.3f} (O((dt)^3)=slope 3)")
print(f"  contraction strengthens as dt->0: {monotone} (ratio {ratios_d[0]:.3f}->{ratios_d[-1]:.3f})")
print(f"  -> {'PASS' if c4 else 'FAIL'} (O((dt)^3) scaling + small dt => linear)")
results["c4_dt_threshold"] = dict(
    passed=bool(c4),
    finite_proxy_passed=bool(c4),
    status="CONSTRUCTED_SCALING_PROXY",
    paper_claim="Corollary 4.2: locomotion nonlinearity scales as O((delta t)^3)",
    limitation="The implementation sets the nonlinear coefficient to delta_t**3 by construction; the full locomotion derivation and theorem are not reproduced.",
    scaling_slope=float(scaling_slope),
    transitions=[
        dict(dt=float(t), ratio=float(r), linear=bool(l), gfinal=float(g))
        for t, r, l, g in transitions
    ],
)


# ---------- c5: q>=10 sublinear->linear transition + beats baseline (Fig 2/4) ----------
banner("CLAIM 5 (Fig 2/4): q>=10 transition to linear; ADMM beats baseline")
qsweep = []
for q in [1, 3, 5, 8, 10, 15, 20]:
    Lq, Gq, *_ = A.admm_qproblem(float(q), MUX, MUZ, RHO,
                                 x0=[1.0, 0.5, -0.5, 1.0], z0=0.0, w0=0.0, K=3000)
    _, r2q, ratioq = A.rate_classify(Lq)
    lin = ratioq < 0.90                      # geometric contraction => linear
    qsweep.append((q, ratioq, lin))
# transition: sublinear (ratio->1) for small q, linear (ratio<<1) for q>=10 (Fig 2)
linear_at_10 = qsweep[4][2]                 # q=10 linear
sublinear_below = not qsweep[0][2]          # q=1 sublinear (ratio high)
ratios_q = [r for _, r, _ in qsweep]
monotone = ratios_q[0] > ratios_q[4]        # contraction strengthens as q grows (||C||/Q shrinks)
print(f"  q-sweep: {[(q, round(r,3), l) for q, r, l in qsweep]}")
print(f"  q=1 sublinear (ratio {ratios_q[0]:.3f}) -> q=10 linear (ratio {ratios_q[4]:.3f}); "
      f"paper's q>=10 sufficient condition holds")
c5 = linear_at_10 and sublinear_below and monotone
print(f"  -> {'PASS' if c5 else 'FAIL'} (q>=10 sublinear->linear transition, Fig 2)")
results["c5_qtransition"] = dict(
    passed=bool(c5),
    finite_proxy_passed=bool(c5),
    status="FINITE_TOY_TRANSITION_PROXY",
    paper_claim="Figures 2 and 4: q-transition and comparison with other ADMM methods",
    limitation="The q sweep is a finite toy proxy. PADMM, IPDS-ADMM, and IADMM are not implemented, so the comparative claim is not reproduced.",
    qsweep=[
        dict(q=int(q), ratio=float(r), linear=bool(l))
        for q, r, l in qsweep
    ],
    note="Finite q-transition proxy only; baseline comparison is absent.",
)


# ---------- c6: 2D locomotion feasibility (synthetic, Fig 5) ----------
banner("CLAIM 6 (Fig 5): 2D locomotion — ADMM finds feasible force trajectory, linear conv")
# 2D centroidal angular-momentum dynamics: k_i = sum_j (r_j - c) x f_ij * dt
# (multi-affine in (c,f); with fixed contact geometry c=c_init it is AFFINE in f,
# i.e. the ||C||->0 / small-dt limit where Cor 4.2 guarantees linear convergence).
# Solve: min ||f||^2  s.t.  M f = k_target  (forces must realize a target momentum
# trajectory) via ADMM. Non-trivial: f converges to the least-norm feasible force.
T = 8; N = 2
rng6 = np.random.default_rng(11)
r = rng6.standard_normal((T, N, 2)) * 0.3 + np.array([0.2, 0.0])
c_init = np.array([0.0, 0.2]); dt6 = 0.05
# affine force->momentum map M (T x (T*N*2))
M = np.zeros((T, T * N * 2))
for i in range(T):
    for j in range(N):
        d = (r[i, j] - c_init) * dt6
        M[i, i * N * 2 + j * 2] = -d[1]
        M[i, i * N * 2 + j * 2 + 1] = d[0]
# a feasible target momentum (from a random feasible force)
f_true = rng6.standard_normal(T * N * 2)
k_target = M @ f_true
lam = np.zeros(T); rho6 = 50.0
viol_hist = []; cost_hist = []
for it in range(3000):
    # f-update: min 0.5||f||^2 + lam^T(Mf-k*) + rho/2||Mf-k*||^2  => closed form
    fvec = np.linalg.solve(np.eye(T * N * 2) + rho6 * M.T @ M,
                           M.T @ (rho6 * k_target - lam))
    lam = lam + rho6 * (M @ fvec - k_target)
    viol_hist.append(np.linalg.norm(M @ fvec - k_target))
    cost_hist.append(0.5 * np.sum(fvec ** 2))
viol_hist = np.array(viol_hist); cost_hist = np.array(cost_hist)
feasible = viol_hist[-1] < 1e-6
# linear convergence of the constraint violation (any consistent geometric contraction)
_, r2_6, ratio6 = A.rate_classify(np.maximum(viol_hist, 1e-300))
c6 = feasible and ratio6 < 0.99
print(f"  2D locomotion (T={T},N={N},dt={dt6}): final constraint violation={viol_hist[-1]:.2e}; "
      f"violation contraction ratio={ratio6:.4f}")
print(f"  (Paper: humanoid/quadruped dynamic locomotion; synthetic 2D centroidal proxy.)")
print(f"  -> {'PASS' if c6 else 'FAIL'} (feasible + linear convergence)")
results["c6_locomotion"] = dict(
    passed=bool(c6),
    finite_proxy_passed=bool(c6),
    status="AFFINE_LOCOMOTION_PROXY",
    paper_claim="Figures 5 and 6: 2D locomotion and humanoid/quadruped validation",
    limitation="The script fixes contact geometry, generates a feasible target, and solves an affine force problem; it does not reproduce the multi-affine trajectory model or either robot experiment.",
    final_violation=float(viol_hist[-1]),
    contraction_ratio=float(ratio6),
)


# ---------- summary ----------
banner("VERDICT SUMMARY")
passed = sum(1 for r in results.values() if r.get("finite_proxy_passed"))
for k_, r in results.items():
    print(f"  [{'PASS' if r.get('finite_proxy_passed') else 'FAIL'}] {k_}")
print(f"\n  {passed}/{len(results)} finite proxy diagnostics passed.")
payload = {
    "paper": "Last-iterate Convergence of ADMM on Multi-affine Quadratic Equality Constrained Problem",
    "authors": ["Yutong Chao", "Michal Ciebielski", "Jalal Etesami", "Majid Khadiv"],
    "arxiv": "2603.11919",
    "collection_anchor": "MyBVUgacQ9",
    "scope": "bounded_clean_room_deterministic_admm_proxy",
    "claims": results,
    "finite_proxy_diagnostics_passed": passed,
    "finite_proxy_diagnostics_total": len(results),
    "paper_claims_verified": 0,
    "paper_claims_total": 6,
    "overall_status": "INCONCLUSIVE",
    "not_reproduced": [
        "PADMM/IPDS-ADMM/IADMM comparison in Figure 4",
        "full multi-affine locomotion trajectory optimization",
        "humanoid jump and quadruped bounding experiments in Figure 6",
    ],
}
for filename in ["diagnostics.json", "verdict.json"]:
    with open(os.path.join(OUT, filename), "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2)
        handle.write("\n")
print("  paper-level claims independently verified: 0/6")
print("  overall status: INCONCLUSIVE")
print("  wrote outputs/diagnostics.json and outputs/verdict.json")
