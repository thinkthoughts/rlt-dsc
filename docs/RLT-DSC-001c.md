# RLT-DSC-001c — Independent model checks and acceptance gate

Status: partial reproduction. Independent Python models were executed locally (six regression tests passed). No original C++ harness or full source build executed; no Lean theorem checked. Model evidence is deliberately not promoted to accepted claim evidence.

## Results

- V1: 195 generated inputs across lengths 0–64, including byte-oriented UTF-8 samples; 1,587 permutation checks (including repeated inputs), malformed inputs rejected by the reference model. No exhaustive coverage of all byte strings or deployed decoder.
- V2: 257,322 model heights summed; upper bound 26,265,418,500,000 base units. Nominal later branches, C++ literals and historical issuance not reproduced.
- V3: all 16/64 abstract leaves, depths 4/6, endpoints reproduced. Actual target realizability and monotonicity remain open.
- V4: exact arithmetic boundaries reproduced; no reachable-state analysis or C++ semantics proof.
- V5: one synthetic ledger example; no historical replay or general proof.

## Run

From repository root with Python 3:

    python3 -m unittest discover -s tests -v
    python3 scripts/check_model.py
    python3 scripts/check_gate.py

For source identity, provide a local clone containing both pinned commits:

    python3 scripts/check_gate.py --source /path/to/CurecoinSource

The gate exits 2 for pending full acceptance even after model checks pass. Other nonzero exits indicate errors or mismatches. No network or live wallet access. Source identity is read-only and checks pinned commits/trees and evidence-only additions; this is not extraction or harness validation. The gate is intentionally incapable of accepting claims at this stage. Later acceptance requires claim-specific independently reviewed evidence, not just a change of registry status.

## Remaining work

Run the source identity check against a local clone, review Claude's harness and stubs, reproduce in an isolated environment, compare semantic results (toolchain metadata may differ), and record exact coverage. Close review obligations only with supporting evidence. Formal proof and external scientific/physical evidence remain separate.
