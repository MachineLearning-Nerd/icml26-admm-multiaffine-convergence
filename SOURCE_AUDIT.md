# Repository and source audit

## Paper association

- Paper: Last-iterate Convergence of ADMM on Multi-affine Quadratic Equality
  Constrained Problem
- arXiv: 2603.11919v1
- OpenReview: DkgGu5AzRD
- Collection anchor: MyBVUgacQ9
- Authors: Yutong Chao, Michal Ciebielski, Jalal Etesami, and Majid Khadiv

## Present source

- repro/src/admm_ma.py — clean-room q-problem, delta-t, rate, and baseline
  helpers.
- repro/src/verify_admm.py — six deterministic diagnostics and raw JSON
  writer.
- repro/src/finalize_gate.py — conservative metadata-only report generator.
- outputs/diagnostics.json — existing six-proxy measurements.
- .trackio/logbook — existing readable experiment notes.

## Added documentation contract

- README.md, STATUS.md, and GATE_READY.md explain scope and gate meaning.
- CLAIM_EVIDENCE.md maps every claim to code, diagnostic key, output, and
  limitation.
- ENVIRONMENT.md records the non-scientific verification boundary.
- REPORT.md, claims.json, reproduction_verdicts.json, AUTONOMOUS_STATE.json,
  and EVIDENCE_MANIFEST.json provide structured status.
- CITATION.cff and AUTHOR_THANK_YOU.md provide citation and appreciation.
- BRANCH_AUDIT.md and verify_final.py record and enforce branch and attribution
  policy.

## Missing paper scope

The repository does not contain the general theorem proofs or assumption
checks, PADMM/IPDS-ADMM/IADMM implementations, full multi-affine locomotion
trajectory optimizer, humanoid or quadruped experiment code, paper-scale
figures, randomized aggregates, or real-robot validation. Those absences are
part of the verdict and are not silently inferred from the finite proxies.
