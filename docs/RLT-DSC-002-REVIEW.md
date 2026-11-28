# RLT-DSC-002 — Candidate registration and preliminary independent review

November 28, 2026. **Retain candidate; full acceptance pending.** This companion record registers external artifacts; no code changes to CureCoin and no promotion of the 001 claim register.

## Pinned artifacts

- [Research branch candidate](https://github.com/thinkthoughts/CurecoinSource/tree/af672cb71d3377137f4ba459268c997929591923)
- [Engineering proposals](https://github.com/thinkthoughts/CurecoinSource/tree/3b6f6ae5b32c7d3283a3aa1c448bfc21b6052139)
- [Verification refinement](https://github.com/thinkthoughts/CurecoinSource/blob/af672cb71d3377137f4ba459268c997929591923/RLT-DSC-002-VERIFICATION-REFINEMENT.md)
- [Sustainability correspondence](https://github.com/thinkthoughts/CurecoinSource/blob/af672cb71d3377137f4ba459268c997929591923/RLT-DSC-002-SUSTAINABILITY-CORRESPONDENCE.md)
- [Machine-readable candidate manifest](../research/dsc-002/manifest.json)

GitHub branch commit/tree identities were checked. The comparison from assessment a8ac58f to research af672cb returned 22 added files and no modified upstream files. Proposal diff and five Lean modules, reproduction entrypoint, differential checker and committed selected axiom report were inspected. This is a preliminary read-only review, not an independent build or a general kernel audit.

## Candidate evidence

| Claim | Reported formal or implementation evidence | Acceptance boundary |
| --- | --- | --- |
| V1 | Ordered round trip, payload counts and marker lemmas; 497 compiled extraction cases | Arbitrary permutation theorem and actual Research Core decoder open |
| V2 | Exact scheduled sum 26,265,418.5 CURE; compiled schedule checks | Actual historical issuance open |
| V3 | Bisection termination, ranges and monotonicity; reported 6,000 three-way cases | Exact source/predicate correspondence and replay open |
| V4 | Exact conditional overflow threshold; compiler-specific overflow observation | Reachability and C++ semantics open |
| V5 | Integer ledger identities | Historical replay and implementation correspondence open |

The selected axiom report covers 15 theorem declarations and reports only standard Lean axioms. It is not a complete independently checked theorem manifest. No external sustainability source verified in this review.

## Findings

| ID | Scope | Issue | Required resolution |
| --- | --- | --- | --- |
| F1 | V1 | Ordered decoder is not a permutation-invariant decoder. | Prove canonical marker-based reconstruction for every permutation; reject malformed, duplicate and missing chunks; deployed decoder correspondence separate. |
| F2 | V2 | Exact scheduled subsidy sum is not actual issuance. | Use upper-bound terminology for chain issuance; replay historical blocks separately. |
| F3 | V1–V5 | Axiom printing and forbidden-token scan are not fail-closed acceptance checks. | Compare independently specified elaborated declarations; enforce axiom policy and proof replay; reject mismatches; adversarial tests. |
| F4 | V4 | Overflow reachability remains conditional. | Register input value-age premises and prove or measure their applicability; no consensus changes. |
| F5 | V5/D2 | Registration-adjusted supply is not total spendable supply. | Specify output identification, spentness, false positives, other unspendable outputs and cryptographic assumptions. |
| F6 | SUS-02 | Relative folding energy dominance and sustainability improvement are unmeasured. | Specify workload equivalence, time/location, energy boundaries, embodied emissions and uncertainty; verify external sources. |

## Proposal boundary

P1 wallet ASCII policy requires external username requirements; P2 read-only RPC requires locking, cost, interface and unit review; P3 documentation needs precise model terminology; P4 changes consensus and must remain unmerged, pending historical analysis and coordinated maintainer decision. P5 is consensus-sensitive design only. P6 specification-linked CI is prioritized. No upstream PR, wallet access, live funds or consensus change authorized.

## Next

Claude is working on DSC-002a repairs on a separate research branch, as reported by the operator. After delivery, verify exact pins and independently replay proof and source evidence before any acceptance. DSC-003 candidates: read-only pinned chain replay, D1 signed distribution certificate with explicit privacy and attribution boundaries, D2 registration-output-adjusted accounting, S1 comparable-workload energy measurements. All remain proposed.
