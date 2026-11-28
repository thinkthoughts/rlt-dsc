# RLT-DSC-001b — Candidate specifications

Status: proposed; no independent proof or reproduction accepted. Source locations are reported by the pinned assessment and remain subject to independent inspection.

Source: `a3eb106715638e316eb03af383dc27aad2e89536`. Assessment: `a8ac58f15f3574cce5c4a88d67a8e7d95a46fc58`.

## DSC-V1

**Registration encoding and reference decoding**

- Source: `src/wallet.cpp:2351-2422; src/script.h:530-555; src/wallet.cpp:1400`
- Premises: Byte string u, length n in [0,64], no NUL bytes; model captures registration outputs only, excluding change.
- Statement: k=max(1,ceil(n/16)); each payload has 20 bytes, four-byte prefix and 16-byte NUL-padded chunk; each output has 10000 base units. A strict reference decoder reconstructs u for every permutation of the k outputs. Length >64 rejected by wallet model.
- Limits: Reference decoder is not Research Core; empty input is wallet-function scope, not GUI acceptance; UTF-8 byte length differs from character count.
- Acceptance: Lean proof of round trip, lengths, output count and permutation invariance; independently compare pinned extraction, test lengths 0,16,17,32,33,48,49,64,65, NUL and UTF-8 boundary; reject malformed or duplicate chunks in reference decoder.

## DSC-V2

**Subsidy table and reachable subsidy upper bound**

- Source: `src/main.cpp:958-1039,1738,2255-2256; src/main.h:40`
- Premises: Mainnet height h in [1,257322]; model uses exact base units, excludes genesis, fee component separated; source literal conversion and cutoff correspondence pending.
- Statement: S(1)=23226285000000; S(h)=13000000 for 2<=h<210240; S(h)=6500000 for 210240<=h<=257322. Sum over all these heights =26265418500000 base units. This is an upper bound on PoW subsidy-created value, not actual issuance. Full nominal table from height 2 halves by floor until unit tail; verify exact boundaries separately.
- Limits: Does not establish which heights are PoW, actual coinbase amounts, fees, stake issuance or historical supply.
- Acceptance: Independent exact sum and boundary tests; compare all nominal branches to pinned C++ and verify literal conversions, fee handling and consensus cutoff separately.

## DSC-V3

**Staking-rate termination and output bounds**

- Source: `src/main.cpp:1042-1088; src/main.cpp:48`
- Premises: Abstract integer bisection with lo=10000, hi=130000 pre-fork; lo=40000, hi=520000 post-fork; stop width <=10000; midpoint floor, update one endpoint. Source predicate and fork selection require independent mapping.
- Statement: For arbitrary binary branch decisions, termination after 4 or 6 steps respectively; upper endpoint belongs to 16 or 64 distinct abstract leaf values, with ranges [17500,130000] and [47500,520000]. Actual valid targets form a subset pending realizability proof. Monotonicity requires proof of predicate orientation and nesting.
- Limits: Abstract leaves are not proof of attainable consensus rates; documentation lower bound is not necessarily a fixed annual rate; global tip dependence unresolved.
- Acceptance: Exhaust abstract decision tree, prove termination and bounds; compare exact CBigNum predicate and compact target domain, prove monotonicity or delimit it; separately examine historical height context.

## DSC-V4

**Conditional signed integer arithmetic safety**

- Source: `src/main.cpp:1082,2005-2043`
- Premises: Signed 64-bit nonnegative r,A; r<=R where R=520000 post-fork or 130000 pre-fork; A<=floor((2^63-1)/(33R)).
- Statement: Both intermediate products r*A and r*A*33 fit signed int64; integer division by 12053 equals floor(33*r*A/12053). At r=R, A=bound+1 exceeds signed max in mathematical integers. Bound post-fork 537492542940; pre-fork 2149970171761.
- Limits: No claim that consensus enforces age bound, that overflow occurs on live chain, or that signed overflow wraps.
- Acceptance: Independent exact integer boundary checks and Lean inequality proof; inspect types/evaluation order and all call paths; separately establish reachable age bounds or mark open.

## DSC-V5

**Money-supply bookkeeping identity**

- Source: `src/main.cpp:1676-1716,2184-2186,1503-1529`
- Premises: Sequential accepted block model with exact signed integers; initial supply S0 explicit; delta=out-in; mint=delta+fees; fees nonnegative for ordinary transactions; no claim of C++ overflow safety.
- Statement: S_n=S_0+sum_{i=1..n}(mint_i-fees_i). For PoS with empty coinbase and ordinary transaction fees F, delta=stakeReward-F under corresponding accounting definitions.
- Limits: Ledger identity does not establish historical supply, spendability, registration burn or actual fee classification; those require separate source and chain evidence.
- Acceptance: Prove telescoping in Lean, inspect bookkeeping and fee classifications, test synthetic blocks; historical replay only against separately pinned read-only chain data.

## Review obligations

- **R1 — V1 deployed decoder correspondence:** Locate or obtain deployed decoder and attribution rules; otherwise explicitly open. Status: open.
- **R2 — V1 permutation coverage:** Prove all permutations, not merely reversal; separate malformed-input policy. Status: open.
- **R3 — V2 issuance distinction:** Keep subsidy upper bound separate from historical issuance and spendable supply. Status: open.
- **R4 — V3 realizability:** Do not equate arbitrary decision leaves with attainable valid targets; prove witnesses and validity separately. Status: open.
- **R5 — V4 conditional safety:** Separate arithmetic inequality from reachable consensus-state bound. Status: open.
- **R6 — Tool suitability:** Assess RLT kernel capabilities before assigning large-integer proofs; use Lean exact naturals/integers as initial candidate. Status: open.
- **R7 — Historical determinism:** Review global tip-dependent fork gates and reorganization context; no present-day agreement or historical defect asserted. Status: open.
- **R8 — Evidence integrity:** Independently verify source and assessment identities, extraction/stub fidelity, reproducibility and output coverage. Status: open.

## Gate

All claims remain proposed. 001c must reproduce independently and document failures, source correspondence and exact coverage. Formal proofs are separate from source and observation evidence. No live activity or upstream changes authorized.
