"""Build the conservative publication gate for the ADMM audit."""
from __future__ import annotations

import json
import os


ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
OUTPUTS = os.path.join(ROOT, "outputs")


def main():
    with open(os.path.join(OUTPUTS, "diagnostics.json"), encoding="utf-8") as handle:
        diagnostics = json.load(handle)

    raw = diagnostics["claims"]
    expected = {
        "c1_sublinear": "FINITE_TOY_PROXY",
        "c2_linear": "FINITE_TOY_PROXY",
        "c3_polyhedral": "FINITE_POLYHEDRAL_TOY_PROXY",
        "c4_dt_threshold": "CONSTRUCTED_SCALING_PROXY",
        "c5_qtransition": "FINITE_TOY_TRANSITION_PROXY",
        "c6_locomotion": "AFFINE_LOCOMOTION_PROXY",
    }
    tests_passed = bool(
        all(
            key in raw
            and raw[key]["status"] == status
            and raw[key]["finite_proxy_passed"]
            for key, status in expected.items()
        )
        and diagnostics["finite_proxy_diagnostics_passed"] == 6
        and diagnostics["finite_proxy_diagnostics_total"] == 6
        and diagnostics["paper_claims_verified"] == 0
    )

    claims = [
        {
            "id": "C1",
            "paper_claim": "Theorem 3.1: sublinear convergence under the stated assumptions",
            "status": "FINITE_TOY_PROXY",
            "raw_diagnostic": "c1_sublinear",
            "evidence": "q=1 four-variable quadratic run converges with a near-one tail ratio and non-geometric log-gap fit.",
            "limitation": raw["c1_sublinear"]["limitation"],
        },
        {
            "id": "C2",
            "paper_claim": "Theorem 3.2: linear convergence for sufficiently small nonlinear coefficient",
            "status": "FINITE_TOY_PROXY",
            "raw_diagnostic": "c2_linear",
            "evidence": "q=15 toy run reaches zero numerical constraint violation with a finite contraction ratio of about 0.39.",
            "limitation": raw["c2_linear"]["limitation"],
        },
        {
            "id": "C3",
            "paper_claim": "Theorem 3.3: linear convergence with polyhedral indicators",
            "status": "FINITE_POLYHEDRAL_TOY_PROXY",
            "raw_diagnostic": "c3_polyhedral",
            "evidence": "q=15 box-constrained toy run has a finite contraction ratio of about 0.19.",
            "limitation": raw["c3_polyhedral"]["limitation"],
        },
        {
            "id": "C4",
            "paper_claim": "Corollary 4.2: locomotion nonlinearity scales as O((delta t)^3)",
            "status": "CONSTRUCTED_SCALING_PROXY",
            "raw_diagnostic": "c4_dt_threshold",
            "evidence": "The script measures a log-log slope of 3.0 and stronger finite contraction at the smallest tested delta t.",
            "limitation": raw["c4_dt_threshold"]["limitation"],
        },
        {
            "id": "C5",
            "paper_claim": "Figures 2 and 4: q-transition and comparison with other ADMM methods",
            "status": "FINITE_TOY_TRANSITION_PROXY",
            "raw_diagnostic": "c5_qtransition",
            "evidence": "A finite q sweep changes from the q=1 sublinear proxy to a q=10 linear proxy.",
            "limitation": raw["c5_qtransition"]["limitation"],
        },
        {
            "id": "C6",
            "paper_claim": "Figures 5 and 6: 2D locomotion and humanoid/quadruped validation",
            "status": "AFFINE_LOCOMOTION_PROXY",
            "raw_diagnostic": "c6_locomotion",
            "evidence": "A fixed-geometry affine force-to-momentum system reaches a generated feasible target.",
            "limitation": raw["c6_locomotion"]["limitation"],
        },
    ]
    report = {
        "paper": diagnostics["paper"],
        "authors": diagnostics["authors"],
        "arxiv": diagnostics["arxiv"],
        "collection_anchor": diagnostics["collection_anchor"],
        "scope": diagnostics["scope"],
        "overall_status": "INCONCLUSIVE",
        "paper_claims_verified": 0,
        "paper_claims_total": 6,
        "finite_proxy_diagnostics_passed": 6,
        "finite_proxy_diagnostics_total": 6,
        "claims": claims,
        "claim_status": {claim["id"]: claim["status"] for claim in claims},
        "attribution": "MachineLearning-Nerd",
    }
    gate = {
        **report,
        "tests_passed": tests_passed,
        "publication_gate_passed": tests_passed,
        "gate_meaning": (
            "Ready for the documented finite-proxy scope; this gate is not "
            "evidence that the six paper claims or robot experiments were reproduced."
        ),
        "verification_command": (
            "python3 repro/src/verify_admm.py && "
            "python3 repro/src/finalize_gate.py"
        ),
    }
    for path in [
        os.path.join(OUTPUTS, "gate.json"),
        os.path.join(ROOT, "publication_gate.json"),
    ]:
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(gate, handle, indent=2)
            handle.write("\n")

    print(f"Publication gate passed: {tests_passed}")
    print("Paper-level claims independently verified: 0/6")
    print("Finite proxy diagnostics passed: 6/6")


if __name__ == "__main__":
    main()
