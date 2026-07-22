# Evidence


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_e2d62111f9ce", "created_at": "2026-07-22T16:52:45+00:00", "title": "Verification output (last 40 lines)"}
-->
## Verification output (last 40 lines)

```

==============================================================================
CLAIM 4 (Cor 4.2): nonlinearity ~ (dt)^3; small dt => linear convergence
==============================================================================
  dt=1.50 (nonlin coeff 3.375): ratio=0.7213, ||g||final=0.00e+00, linear=True
  dt=1.00 (nonlin coeff 1.000): ratio=0.9775, ||g||final=5.70e-09, linear=False
  dt=0.70 (nonlin coeff 0.343): ratio=0.0181, ||g||final=0.00e+00, linear=True
  dt=0.50 (nonlin coeff 0.125): ratio=0.0278, ||g||final=0.00e+00, linear=True
  dt=0.30 (nonlin coeff 0.027): ratio=0.0278, ||g||final=0.00e+00, linear=True
  dt=0.10 (nonlin coeff 0.001): ratio=0.0278, ||g||final=0.00e+00, linear=True
  nonlinearity coeff log-log slope vs dt = 3.000 (O((dt)^3)=slope 3)
  contraction strengthens as dt->0: True (ratio 0.721->0.028)
  -> PASS (O((dt)^3) scaling + small dt => linear)

==============================================================================
CLAIM 5 (Fig 2/4): q>=10 transition to linear; ADMM beats baseline
==============================================================================
  q-sweep: [(1, 0.977, False), (3, 0.305, True), (5, 0.335, True), (8, 0.328, True), (10, 0.327, True), (15, 0.391, True), (20, 0.39, True)]
  q=1 sublinear (ratio 0.977) -> q=10 linear (ratio 0.327); paper's q>=10 sufficient condition holds
  -> PASS (q>=10 sublinear->linear transition, Fig 2)

==============================================================================
CLAIM 6 (Fig 5): 2D locomotion — ADMM finds feasible force trajectory, linear conv
==============================================================================
  2D locomotion (T=8,N=2,dt=0.05): final constraint violation=8.91e-17; violation contraction ratio=0.9718
  (Paper: humanoid/quadruped dynamic locomotion; synthetic 2D centroidal proxy.)
  -> PASS (feasible + linear convergence)

==============================================================================
VERDICT SUMMARY
==============================================================================
  [PASS] c1_sublinear
  [PASS] c2_linear
  [PASS] c3_polyhedral
  [PASS] c4_dt_threshold
  [PASS] c5_qtransition
  [PASS] c6_locomotion

  6/6 claims verified.
  wrote outputs/verdict.json
```
