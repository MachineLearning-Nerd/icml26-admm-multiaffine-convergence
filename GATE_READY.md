# Publication gate

This repository is ready to publish as a documented finite-proxy audit.

- Finite proxy diagnostics passed: **6/6**
- Paper-level claims independently verified: **0/6**
- Overall status: **INCONCLUSIVE**
- Missing: comparison baselines, full multi-affine locomotion, humanoid and quadruped experiments

Run:

~~~bash
python3 repro/src/verify_admm.py
python3 repro/src/finalize_gate.py
~~~

[outputs/gate.json](outputs/gate.json) is authoritative. A passing publication gate means that the raw finite diagnostics and their conservative interpretation agree; it is not a claim that the six paper claims were reproduced.
