# ADMM multi-affine convergence — audit status

Paper: Last-iterate Convergence of ADMM on Multi-affine Quadratic Equality
Constrained Problem

Authors: Yutong Chao, Michal Ciebielski, Jalal Etesami, and Majid Khadiv

Paper: arXiv 2603.11919v1

OpenReview: DkgGu5AzRD

Collection anchor: MyBVUgacQ9

## Verdict

**INCONCLUSIVE — 0/6 complete paper claims independently verified.**

The existing repository contains six deterministic finite diagnostics, all of
which pass within their stated synthetic or affine scope. They are partial
proxies, not theorem verification or reproduction of the paper's experiments.

| Claim | Status | What the existing evidence shows |
| --- | --- | --- |
| C1 — Theorem 3.1 | FINITE_TOY_PROXY | q=1 four-variable quadratic with a near-one finite tail ratio. |
| C2 — Theorem 3.2 | FINITE_TOY_PROXY | q=15 toy run with finite geometric contraction. |
| C3 — Theorem 3.3 | FINITE_POLYHEDRAL_TOY_PROXY | q=15 box-constrained quadratic proxy. |
| C4 — Corollary 4.2 | CONSTRUCTED_SCALING_PROXY | delta-t cubing is set in the implementation and measured. |
| C5 — Figures 2 and 4 | FINITE_TOY_TRANSITION_PROXY | q sweep; PADMM, IPDS-ADMM, and IADMM are absent. |
| C6 — Figures 5 and 6 | AFFINE_LOCOMOTION_PROXY | Fixed-geometry affine force feasibility; robot experiments are absent. |

## Gate

- Finite proxy diagnostics passed: 6/6
- Scoped evidence points: 12/12
- Complete paper claims independently verified: 0/6
- Current score claim: false
- Full-paper publication: not allowed

The authoritative machine-readable files are
[outputs/verdict.json](outputs/verdict.json),
[outputs/gate.json](outputs/gate.json), and
[publication_gate.json](publication_gate.json). The detailed production
ledger is [CLAIM_EVIDENCE.md](CLAIM_EVIDENCE.md).
