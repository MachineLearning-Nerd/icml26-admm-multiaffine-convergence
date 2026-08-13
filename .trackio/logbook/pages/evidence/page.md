# Evidence

## Finite diagnostics

- C1 runs the four-variable q=1 toy and measures a near-one tail ratio.
- C2 runs q=15 and measures a finite contraction ratio.
- C3 adds a box projection to q=15.
- C4 sets the nonlinear coefficient to delta_t cubed and measures the resulting toy trend.
- C5 sweeps q but does not implement PADMM, IPDS-ADMM, or IADMM.
- C6 solves a fixed-geometry affine force feasibility problem with a generated feasible target.

The raw measurements and limitations are in outputs/diagnostics.json. The real-robot and comparison claims are not inferred from these proxies.
