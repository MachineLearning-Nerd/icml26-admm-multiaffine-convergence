# Environment and execution contract

This standardization consumes the existing raw diagnostics. It does not run
the scientific implementation or regenerate experiment measurements.

## Metadata-only commands

~~~bash
python3 repro/src/finalize_gate.py
python3 verify_final.py
~~~

The finalizer reads outputs/diagnostics.json and writes the canonical verdict
and gate files. The final verifier checks documentation, structured counts,
claim statuses, branch refs, commit identities, recovery markers, and
fail-closed publication flags.

## Scientific source retained for provenance

The original diagnostic command is:

~~~bash
python3 repro/src/verify_admm.py
~~~

It is retained as provenance only for this documentation pass. The six
measurements in outputs/diagnostics.json are existing evidence. No GPU,
robotics stack, real-robot hardware, or paper-scale dataset is assumed.

If raw diagnostics are regenerated later, rerun finalize_gate.py and
verify_final.py, then review the claim ledger before publication.
