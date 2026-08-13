# Verification run

~~~bash
python3 repro/src/verify_admm.py
python3 repro/src/finalize_gate.py
~~~

Current result:

- finite proxy diagnostics passed: 6/6
- paper-level claims independently verified: 0/6
- overall status: INCONCLUSIVE
- publication gate: passed for the documented proxy scope

The gate does not cover the paper’s comparison baselines, complete locomotion formulation, or robot experiments.
