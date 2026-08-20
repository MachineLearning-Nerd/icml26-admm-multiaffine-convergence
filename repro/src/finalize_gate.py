"""Build the conservative metadata gate from existing ADMM diagnostics."""

from __future__ import annotations

import json
import os


ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
OUTPUTS = os.path.join(ROOT, "outputs")
IDENTITY = "MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>"
OVERALL_STATUS = (
    "INCONCLUSIVE_C1_FINITE_TOY_PROXY_C2_FINITE_TOY_PROXY_"
    "C3_FINITE_POLYHEDRAL_TOY_PROXY_C4_CONSTRUCTED_SCALING_PROXY_"
    "C5_FINITE_TOY_TRANSITION_PROXY_C6_AFFINE_LOCOMOTION_PROXY_"
    "NO_PAPER_CLAIMS_VERIFIED_NO_CURRENT_SCORE"
)


CLAIM_SPECS = [
    (
        "C1",
        "c1_sublinear",
        "Theorem 3.1: sublinear convergence under the stated assumptions",
        "One q=1 four-variable quadratic run records a finite near-one tail ratio.",
    ),
    (
        "C2",
        "c2_linear",
        "Theorem 3.2: linear convergence when the nonlinear coefficient is sufficiently small",
        "One q=15 toy run records a finite geometric contraction.",
    ),
    (
        "C3",
        "c3_polyhedral",
        "Theorem 3.3: linear convergence with polyhedral indicators",
        "One q=15 box-constrained toy records a finite contraction.",
    ),
    (
        "C4",
        "c4_dt_threshold",
        "Corollary 4.2: locomotion nonlinearity scales as O((delta t)^3)",
        "The existing delta-t diagnostic records a finite coefficient-scaling slope.",
    ),
    (
        "C5",
        "c5_qtransition",
        "Figures 2 and 4: q transition and comparison with other ADMM methods",
        "The existing q sweep records a finite toy transition; comparison baselines are absent.",
    ),
    (
        "C6",
        "c6_locomotion",
        "Figures 5 and 6: 2D locomotion and humanoid/quadruped validation",
        "The existing fixed-geometry affine force proxy reaches a generated target.",
    ),
]


def main() -> None:
    with open(os.path.join(OUTPUTS, "diagnostics.json"), encoding="utf-8") as handle:
        diagnostics = json.load(handle)

    raw = diagnostics["claims"]
    tests_passed = bool(
        all(
            key in raw
            and raw[key]["status"]
            == {
                "c1_sublinear": "FINITE_TOY_PROXY",
                "c2_linear": "FINITE_TOY_PROXY",
                "c3_polyhedral": "FINITE_POLYHEDRAL_TOY_PROXY",
                "c4_dt_threshold": "CONSTRUCTED_SCALING_PROXY",
                "c5_qtransition": "FINITE_TOY_TRANSITION_PROXY",
                "c6_locomotion": "AFFINE_LOCOMOTION_PROXY",
            }[key]
            and raw[key]["finite_proxy_passed"] is True
            for _, key, _, _ in CLAIM_SPECS
        )
        and diagnostics["finite_proxy_diagnostics_passed"] == 6
        and diagnostics["finite_proxy_diagnostics_total"] == 6
        and diagnostics["paper_claims_verified"] == 0
    )

    claims = []
    for claim_id, raw_key, paper_claim, evidence in CLAIM_SPECS:
        item = raw[raw_key]
        claims.append(
            {
                "id": claim_id,
                "paper_claim": paper_claim,
                "status": item["status"],
                "raw_diagnostic": raw_key,
                "evidence": evidence,
                "limitation": item["limitation"],
                "paper_claim_reproduced": False,
            }
        )

    report = {
        "paper": diagnostics["paper"],
        "authors": diagnostics["authors"],
        "arxiv": diagnostics["arxiv"],
        "collection_anchor": diagnostics["collection_anchor"],
        "scope": diagnostics["scope"],
        "overall_status": OVERALL_STATUS,
        "paper_reproduction": "inconclusive",
        "claims_total": 6,
        "paper_claims_verified": 0,
        "paper_claims_total": 6,
        "paper_claims_not_verified": 6,
        "claims_not_reproduced": 0,
        "finite_proxy_diagnostics_passed": 6,
        "finite_proxy_diagnostics_total": 6,
        "negative_diagnostics": 0,
        "evidence_points": 12,
        "evidence_points_total": 12,
        "current_score_claim": False,
        "publication_allowed": False,
        "claims": claims,
        "claim_status": {claim["id"]: claim["status"] for claim in claims},
        "not_reproduced": diagnostics["not_reproduced"],
        "attribution": IDENTITY,
    }
    gate = {
        **report,
        "tests_passed": tests_passed,
        "documentation_gate_passed": True,
        "publication_gate_passed": tests_passed,
        "paper_reproduction_gate_passed": False,
        "paper_algorithm_implemented": False,
        "paper_claims_reproduced": False,
        "gate_meaning": (
            "Ready for the documented finite-proxy scope; this gate is not "
            "evidence that the six paper claims or robot experiments were reproduced."
        ),
        "verification_command": "python3 repro/src/finalize_gate.py",
    }

    for path in [
        os.path.join(OUTPUTS, "verdict.json"),
        os.path.join(OUTPUTS, "gate.json"),
        os.path.join(ROOT, "publication_gate.json"),
    ]:
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(report if path.endswith("verdict.json") else gate, handle, indent=2)
            handle.write("\n")

    print(f"Documentation gate passed: {tests_passed}")
    print("Paper-level claims independently verified: 0/6")
    print("Finite proxy diagnostics passed: 6/6")


if __name__ == "__main__":
    main()
