# ICML 2026 — Last-iterate Convergence of ADMM on Multi-affine Quadratic Equality Constrained Problems

Independent evidence audit for **“Last-iterate Convergence of ADMM on Multi-affine Quadratic Equality Constrained Problem”** by Yutong Chao, Michal Ciebielski, Jalal Etesami, and Majid Khadiv.

[GitHub repository](https://github.com/MachineLearning-Nerd/icml26-admm-multiaffine-convergence)

> **Status: INCONCLUSIVE at paper level.** Six of six bounded deterministic diagnostics pass, but **0/6 paper-level claims are independently verified**. The real-robot experiments and the comparison baselines are not reproduced.

## Paper

- arXiv: [2603.11919](https://arxiv.org/abs/2603.11919) (v1, 2026-03-12)
- Paper HTML: [arxiv.org/html/2603.11919](https://arxiv.org/html/2603.11919)
- Public OpenReview paper record: [DkgGu5AzRD](https://openreview.net/forum?id=DkgGu5AzRD)
- Collection anchor in the original repository: MyBVUgacQ9

The paper studies non-convex optimization with multi-affine quadratic equality constraints:

minimize F(x) + phi(z) subject to A(x) + Qz = 0.

It analyzes block-coordinate ADMM under strong-convexity, smoothness, subanalyticity, and full-row-rank assumptions. The paper establishes last-iterate convergence and sublinear behavior, gives linear-rate conditions when the nonlinear coefficient is sufficiently small, extends a result to polyhedral indicator constraints, and applies the framework to discretized robotic locomotion. Its experiments include a q-controlled toy problem, comparisons with PADMM/IPDS-ADMM/IADMM, a 2D locomotion example, and humanoid and quadruped robot demonstrations.

This repository is a clean-room NumPy diagnostic. It is not a full implementation of the paper’s theorem assumptions, locomotion formulation, comparison baselines, or robot experiments.

## Evidence summary

| ID | Paper claim or experiment | Evidence produced here | Status |
|---|---|---|---|
| C1 | Theorem 3.1: sublinear convergence | One q=1 four-variable quadratic run with a near-one tail ratio | FINITE_TOY_PROXY |
| C2 | Theorem 3.2: linear convergence for small nonlinearity | One q=15 toy run with a finite contraction ratio | FINITE_TOY_PROXY |
| C3 | Theorem 3.3: polyhedral-indicator linear convergence | One q=15 box-constrained toy run | FINITE_POLYHEDRAL_TOY_PROXY |
| C4 | Corollary 4.2: O((delta t)^3) locomotion nonlinearity | Direct coefficient-scaling and finite delta-t convergence diagnostic | CONSTRUCTED_SCALING_PROXY |
| C5 | Figures 2 and 4: q transition and method comparison | q sweep only; comparison methods are absent | FINITE_TOY_TRANSITION_PROXY |
| C6 | Figures 5 and 6: locomotion and robot validation | Fixed-geometry affine force feasibility proxy; no robot experiment | AFFINE_LOCOMOTION_PROXY |

The six passing results are finite diagnostics, not six reproduced paper claims. A proxy pass means that the recorded computation behaved as expected under its stated synthetic setup.

## How each claim is produced

Run:

~~~bash
python3 repro/src/verify_admm.py
python3 repro/src/finalize_gate.py
~~~

The verifier writes raw measurements to [outputs/diagnostics.json](outputs/diagnostics.json) and [outputs/verdict.json](outputs/verdict.json). The finalizer writes the conservative six-claim report to [outputs/gate.json](outputs/gate.json) and [publication_gate.json](publication_gate.json).

### C1 — Theorem 3.1 proxy

admm_qproblem is run on the four-variable constraint x1*x2 - x3*x4 + q*z + 1 = 0 with q=1, rho=5, and a fixed initialization. rate_classify measures the augmented-Lagrangian gap and constraint violation. A decreasing run with a non-geometric log-gap fit and tail ratio near one is recorded as the finite sublinear proxy.

### C2 — Theorem 3.2 proxy

The same toy problem is run with q=15. The diagnostic records the final constraint violation and a tail contraction ratio. This checks one finite geometric-contraction instance; it does not check the paper’s condition involving Q, C, the limit point, or the Lagrangian Hessian.

### C3 — Theorem 3.3 proxy

The q=15 toy problem is run with a box projection on each x block. The finite contraction and final violation are recorded. The box is a single synthetic polyhedral indicator, not a validation of the general nonsmooth proof.

### C4 — Corollary 4.2 proxy

admm_deltat explicitly sets the nonlinear coefficient to delta_t^3, runs several delta-t values, and fits the known coefficient sequence on a log-log scale. The slope is 3.0 in this implementation. Because the scaling is built into the diagnostic, this is labeled CONSTRUCTED_SCALING_PROXY; the full robotic derivation is not reproduced.

### C5 — Figures 2 and 4 proxy

The verifier sweeps q in 1, 3, 5, 8, 10, 15, and 20 and records whether the toy contraction threshold changes. It does not implement PADMM, IPDS-ADMM, or IADMM, so the comparative performance claim is not reproduced.

### C6 — Figures 5 and 6 proxy

The script constructs a fixed contact-geometry force-to-momentum matrix M, generates a target k_target from a random feasible force, and solves M f = k_target with a linear equality-constrained update. This makes feasibility easy to audit, but it is an affine special case and not the paper’s multi-affine trajectory optimization. No humanoid jump, quadruped bounding, kinematics tracking, randomized trial, or robot result is present.

## What is not reproduced

- the assumptions and general proof paths of Theorems 3.1–3.3;
- exact multi-affine locomotion dynamics with variable center of mass;
- PADMM, IPDS-ADMM, and IADMM comparison curves;
- the paper’s dynamic locomotion setup and Figure 6 robot demonstrations;
- real-robot or high-dimensional kinematics execution;
- all reported random trials, parameter sweeps, and paper figures.

## Repository map

- [repro/src/admm_ma.py](repro/src/admm_ma.py) — clean-room ADMM toy solvers, delta-t construction, rate classifier, and a gradient-descent baseline helper.
- [repro/src/verify_admm.py](repro/src/verify_admm.py) — six bounded diagnostics and JSON generation.
- [repro/src/finalize_gate.py](repro/src/finalize_gate.py) — conservative paper-claim gate.
- [outputs/](outputs) — raw diagnostics, verdict, and gate reports.
- [.trackio/logbook/](.trackio/logbook) — readable experiment notes.
- [STATUS.md](STATUS.md), [GATE_READY.md](GATE_READY.md), [BRANCH_AUDIT.md](BRANCH_AUDIT.md) — status, gate interpretation, and branch record.

## Branches and attribution

The cleaned publication branch is main. The original snapshot used master and had no orx or orx-* branch. See [BRANCH_AUDIT.md](BRANCH_AUDIT.md) for the migration and identity checks.

Approved cleanup commits are attributed to **MachineLearning-Nerd**. This is repository-maintenance attribution and does not imply authorship of the paper or its code.

## Citation

~~~bibtex
@misc{chao2026lastiterate,
  title        = {Last-iterate Convergence of ADMM on Multi-affine Quadratic Equality Constrained Problem},
  author       = {Chao, Yutong and Ciebielski, Michal and Etesami, Jalal and Khadiv, Majid},
  year         = {2026},
  eprint       = {2603.11919},
  archivePrefix = {arXiv},
  primaryClass = {math.OC},
  url          = {https://arxiv.org/abs/2603.11919}
}
~~~

## Thank you

Thank you to Yutong Chao, Michal Ciebielski, Jalal Etesami, and Majid Khadiv for sharing the paper’s mathematical formulation, convergence analysis, and robotics motivation. This audit records a deliberately limited clean-room check so readers can distinguish finite toy evidence from the paper’s general guarantees and real-system experiments.
