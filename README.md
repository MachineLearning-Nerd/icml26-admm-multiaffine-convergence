# ICML 2026 — ADMM on Multi-Affine Quadratic Constraints

Paper-level result: **INCONCLUSIVE**.

This repository is an independent, bounded clean-room audit of **Last-iterate
Convergence of ADMM on Multi-affine Quadratic Equality Constrained Problem**.
It contains six deterministic NumPy diagnostics for selected toy,
constructed-scaling, and affine special-case behaviors. It does not reproduce
the paper's general proofs, comparison baselines, full locomotion model, or
robot experiments.

Six of six finite proxies pass, but zero of six complete paper claims are
independently verified. The repository is suitable for publication as a
scoped audit only; it makes no current external score claim.

## Paper

- Title: Last-iterate Convergence of ADMM on Multi-affine Quadratic Equality Constrained Problem
- Authors: Yutong Chao, Michal Ciebielski, Jalal Etesami, and Majid Khadiv
- arXiv: [2603.11919](https://arxiv.org/abs/2603.11919), version 1
- OpenReview: [DkgGu5AzRD](https://openreview.net/forum?id=DkgGu5AzRD)
- Collection anchor: MyBVUgacQ9
- Canonical repository: [MachineLearning-Nerd/icml26-admm-multiaffine-convergence](https://github.com/MachineLearning-Nerd/icml26-admm-multiaffine-convergence)

The paper studies block-coordinate ADMM for non-convex problems with
multi-affine quadratic equality constraints. It develops last-iterate
convergence results, conditions for sublinear and linear behavior, a
polyhedral-indicator extension, and a robotics-motivated locomotion
formulation. The reported experiments include q-controlled toy problems,
method comparisons, 2D locomotion, and humanoid and quadruped demonstrations.

## Claim-to-evidence summary

| ID | Paper target | Evidence produced here | Status |
| --- | --- | --- | --- |
| C1 | Theorem 3.1: sublinear convergence | One q=1 four-variable quadratic run | FINITE_TOY_PROXY |
| C2 | Theorem 3.2: linear convergence for small nonlinearity | One q=15 toy run with finite contraction | FINITE_TOY_PROXY |
| C3 | Theorem 3.3: polyhedral-indicator linear convergence | One q=15 box-constrained toy run | FINITE_POLYHEDRAL_TOY_PROXY |
| C4 | Corollary 4.2: O((delta t)^3) locomotion scaling | Coefficient scaling and finite delta-t transition diagnostic | CONSTRUCTED_SCALING_PROXY |
| C5 | Figures 2 and 4: q transition and method comparison | q sweep; comparison methods are absent | FINITE_TOY_TRANSITION_PROXY |
| C6 | Figures 5 and 6: locomotion and robot validation | Fixed-geometry affine force-feasibility proxy | AFFINE_LOCOMOTION_PROXY |

These statuses describe local finite evidence, not successful reproduction of
the associated paper claims. The machine-readable claim contract is in
[claims.json](claims.json), and the production paths and limitations are in
[CLAIM_EVIDENCE.md](CLAIM_EVIDENCE.md).

## How each claim is produced

The repository's existing raw measurements are preserved in
[outputs/diagnostics.json](outputs/diagnostics.json). The original scientific
runner is [repro/src/verify_admm.py](repro/src/verify_admm.py), and its
clean-room implementation is [repro/src/admm_ma.py](repro/src/admm_ma.py).
This documentation workflow consumes the recorded diagnostics; it does not run
the scientific implementation.

The metadata-only publication path is:

~~~bash
python3 repro/src/finalize_gate.py
python3 verify_final.py
~~~

The finalizer converts the existing raw diagnostics into
[outputs/verdict.json](outputs/verdict.json), [outputs/gate.json](outputs/gate.json),
and [publication_gate.json](publication_gate.json). The final verifier checks
the claim statuses, evidence counts, required documentation, branch policy,
attribution, and fail-closed publication flags.

## Evidence boundary

- Finite proxy diagnostics passed: **6/6**
- Scoped evidence points: **12/12**
- Complete paper claims independently verified: **0/6**
- Current score claim: **false**
- Publication as a full reproduction: **not allowed**

The following remain outside the verified boundary:

- theorem assumptions, proofs, and general convergence guarantees;
- PADMM, IPDS-ADMM, and IADMM comparison implementations and curves;
- the full multi-affine locomotion trajectory optimization;
- the paper's humanoid jump and quadruped bounding demonstrations;
- random-trial aggregates, paper figures, and real-robot validation.

## Repository map

- [repro/src/admm_ma.py](repro/src/admm_ma.py) — clean-room toy ADMM solvers and rate helpers.
- [repro/src/verify_admm.py](repro/src/verify_admm.py) — source of the six existing diagnostics.
- [repro/src/finalize_gate.py](repro/src/finalize_gate.py) — metadata-only conservative gate generator.
- [outputs/diagnostics.json](outputs/diagnostics.json) — existing raw measurements.
- [CLAIM_EVIDENCE.md](CLAIM_EVIDENCE.md) — claim-to-evidence production ledger.
- [SOURCE_AUDIT.md](SOURCE_AUDIT.md) — contents and missing-scope audit.
- [STATUS.md](STATUS.md) — concise reproduction status.
- [BRANCH_AUDIT.md](BRANCH_AUDIT.md) — branch and history normalization record.
- [verify_final.py](verify_final.py) — fail-closed final-state verifier.

## Branches and attribution

main is the only canonical publication branch. The former repository name was
icml26-repro-MyBVUgacQ9-admm-multiaffine; the live repository is now
icml26-admm-multiaffine-convergence. See [BRANCH_AUDIT.md](BRANCH_AUDIT.md)
for the recovery bundle, source tip, branch policy, and identity normalization.

Reachable maintenance commits use:

MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>

This is repository-maintenance attribution and does not claim authorship of
the paper or its implementation.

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

The repository metadata citation is also available in
[CITATION.cff](CITATION.cff).

## Thank you

Thank you to Yutong Chao, Michal Ciebielski, Jalal Etesami, and Majid Khadiv
for sharing the paper's mathematical formulation, convergence analysis, and
robotics motivation. This independent audit makes the finite toy evidence and
its limitations explicit so readers can distinguish a bounded diagnostic from
the paper's general guarantees and real-system experiments.

See [AUTHOR_THANK_YOU.md](AUTHOR_THANK_YOU.md) for the standalone note.
