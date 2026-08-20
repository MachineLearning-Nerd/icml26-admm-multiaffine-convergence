# Claim-to-evidence production ledger

This ledger maps each paper target to the existing local code and recorded
output. Every paper-level claim remains explicitly unverified. A finite proxy
pass is evidence about the bounded construction only.

## Evidence accounting

| Claim | Scoped points | Available points | Status |
| --- | ---: | ---: | --- |
| C1 | 2 | 2 | FINITE_TOY_PROXY |
| C2 | 2 | 2 | FINITE_TOY_PROXY |
| C3 | 2 | 2 | FINITE_POLYHEDRAL_TOY_PROXY |
| C4 | 2 | 2 | CONSTRUCTED_SCALING_PROXY |
| C5 | 2 | 2 | FINITE_TOY_TRANSITION_PROXY |
| C6 | 2 | 2 | AFFINE_LOCOMOTION_PROXY |
| Total | 12 | 12 | INCONCLUSIVE |

The point count is an internal completeness measure for this bounded audit. It
is not a probability, confidence score, or paper-reproduction score.

## C1 — sublinear convergence

- Paper target: Theorem 3.1.
- Production code: repro/src/admm_ma.py, function admm_qproblem.
- Diagnostic runner: repro/src/verify_admm.py, c1_sublinear.
- Raw output: outputs/diagnostics.json:claims.c1_sublinear.
- Canonical verdict: outputs/verdict.json:C1.
- Existing finite result: q=1 reaches a final constraint violation of
  3.187407449090074e-09, with tail ratio 0.9896587048810082 and log-line
  R2 0.8293341122098918.
- Status: FINITE_TOY_PROXY.
- Limitation: one four-variable quadratic with fixed parameters; no general
  theorem assumptions are certified.

## C2 — linear convergence

- Paper target: Theorem 3.2.
- Production code: repro/src/admm_ma.py, function admm_qproblem.
- Diagnostic runner: repro/src/verify_admm.py, c2_linear.
- Raw output: outputs/diagnostics.json:claims.c2_linear.
- Canonical verdict: outputs/verdict.json:C2.
- Existing finite result: q=15 reaches zero numerical constraint violation
  with tail contraction ratio 0.39072179742657637.
- Status: FINITE_TOY_PROXY.
- Limitation: one finite contraction is not verification of the theorem's
  bound, assumptions, or general last-iterate result.

## C3 — polyhedral indicators

- Paper target: Theorem 3.3.
- Production code: repro/src/admm_ma.py, function admm_qproblem with
  box=(-2.0, 2.0).
- Diagnostic runner: repro/src/verify_admm.py, c3_polyhedral.
- Raw output: outputs/diagnostics.json:claims.c3_polyhedral.
- Canonical verdict: outputs/verdict.json:C3.
- Existing finite result: q=15 box-constrained toy with tail contraction
  ratio 0.1919379787966685.
- Status: FINITE_POLYHEDRAL_TOY_PROXY.
- Limitation: one box-constrained toy does not check general nonsmooth
  theorem conditions.

## C4 — delta-t scaling

- Paper target: Corollary 4.2.
- Production code: repro/src/admm_ma.py, function admm_deltat.
- Diagnostic runner: repro/src/verify_admm.py, c4_dt_threshold.
- Raw output: outputs/diagnostics.json:claims.c4_dt_threshold.
- Canonical verdict: outputs/verdict.json:C4.
- Existing finite result: measured log-log scaling slope
  3.000000000000001 with finite delta-t transitions.
- Status: CONSTRUCTED_SCALING_PROXY.
- Limitation: the implementation directly sets the nonlinear coefficient to
  delta_t**3; the full locomotion derivation and theorem are not reproduced.

## C5 — q transition and comparisons

- Paper target: Figures 2 and 4.
- Production code: repro/src/admm_ma.py, function admm_qproblem.
- Diagnostic runner: repro/src/verify_admm.py, c5_qtransition.
- Raw output: outputs/diagnostics.json:claims.c5_qtransition.
- Canonical verdict: outputs/verdict.json:C5.
- Existing finite result: q sweep records a finite transition from q=1 to
  q=10 and above.
- Status: FINITE_TOY_TRANSITION_PROXY.
- Limitation: PADMM, IPDS-ADMM, and IADMM are not implemented; the
  comparative performance claim is not reproduced.

## C6 — locomotion and robot validation

- Paper target: Figures 5 and 6.
- Production code: repro/src/verify_admm.py, fixed-geometry force map and
  affine update loop.
- Raw output: outputs/diagnostics.json:claims.c6_locomotion.
- Canonical verdict: outputs/verdict.json:C6.
- Existing finite result: generated feasible target reaches final violation
  8.905148516050336e-17 with contraction ratio 0.9717528157422637.
- Status: AFFINE_LOCOMOTION_PROXY.
- Limitation: fixed contact geometry and generated target reduce the problem
  to an affine force-feasibility special case. The multi-affine trajectory,
  humanoid jump, quadruped bounding, and real-robot experiments are absent.

## Reproduction boundary

All six finite diagnostics pass within the recorded scope, but
paper_claim_reproduced is false for every claim in claims.json. The result is
INCONCLUSIVE, not a six-claim reproduction.
