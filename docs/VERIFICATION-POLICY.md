# Verification policy

Separate the human claim, written specification, proved relationship and physical record.

Evidence classes:
- Source identity: full commit/tree identifiers, artifact hashes and exact paths.
- Source correspondence: extraction or translation justified against pinned implementation, with stubs and assumptions explicit.
- Bounded computational evidence: reproducible tests with stated coverage and limitations.
- Checked mathematical proof: exact statement, premises, toolchain, axiom policy and checker result.
- Observation: provenance, units, time, uncertainty and measurement method.
- Design objective: proposed direction, never evidence of achievement.

No claim graduates from proposed to accepted without explicit review and evidence appropriate to its class. A finite test is not a universal proof. A mathematical model is not automatically an implementation proof. A valid monetary record is not a scientific or environmental observation.

Pin source and toolchains, preserve raw results, independently reproduce, record negative results and reject stale or mismatched evidence. Use Lean or RLT only where their supported domains and proof obligations fit; large integers are not assumed supported by the current RLT kernel.

Keep research branches unmerged until reviewed. No live wallet, key, funds, transactions or changes to consensus in this stage. Do not publish secret material. Upstream submissions and public claims require separate review.
