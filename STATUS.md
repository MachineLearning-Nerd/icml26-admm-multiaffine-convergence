# ADMM multi-affine convergence — audit status

Paper: [Last-iterate Convergence of ADMM on Multi-affine Quadratic Equality Constrained Problem](https://arxiv.org/abs/2603.11919)

Authors: Yutong Chao, Michal Ciebielski, Jalal Etesami, Majid Khadiv

Collection anchor: MyBVUgacQ9
Public OpenReview paper record: [DkgGu5AzRD](https://openreview.net/forum?id=DkgGu5AzRD)

## Verdict

**INCONCLUSIVE — 0/6 paper-level claims independently verified.**

The repository contains six deterministic NumPy diagnostics, and all six finite proxy checks pass. They cover selected toy behaviors but not the general theorem assumptions or the paper’s full experiments.

| Claim | Status | Actual evidence |
|---|---|---|
| C1 — Theorem 3.1 | FINITE_TOY_PROXY | q=1 four-variable quadratic with sublinear-looking finite tail. |
| C2 — Theorem 3.2 | FINITE_TOY_PROXY | q=15 four-variable quadratic with finite geometric contraction. |
| C3 — Theorem 3.3 | FINITE_POLYHEDRAL_TOY_PROXY | q=15 box-constrained quadratic proxy. |
| C4 — Corollary 4.2 | CONSTRUCTED_SCALING_PROXY | delta_t cubing is set directly in the implementation, then measured. |
| C5 — Figures 2 and 4 | FINITE_TOY_TRANSITION_PROXY | q sweep; PADMM/IPDS-ADMM/IADMM are not implemented. |
| C6 — Figures 5 and 6 | AFFINE_LOCOMOTION_PROXY | Fixed-geometry affine force feasibility; real robot experiments are absent. |

## Reproduce

~~~bash
python3 repro/src/verify_admm.py
python3 repro/src/finalize_gate.py
~~~

Raw measurements are in [outputs/diagnostics.json](outputs/diagnostics.json). The publication interpretation is in [outputs/gate.json](outputs/gate.json) and [publication_gate.json](publication_gate.json).
