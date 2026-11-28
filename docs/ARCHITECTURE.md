# Architecture and trust boundaries

The following is a provisional map based on the pinned source assessment and wallet README. Independent source review remains open.

| Layer | Candidate evidence | Boundary |
| --- | --- | --- |
| Physical resources | Electricity, hardware, cooling, elapsed time | External measurements |
| Scientific computation | Folding@home work units and result acceptance | External service |
| Contribution accounting | Username, team, points | External records |
| Registration | CureCoin wallet encoder | Candidate source correspondence |
| Reward accounting | Research Core decoder and points-to-reward rule | External implementation not established |
| Monetary records | Wallet/node transaction and consensus rules | Pinned C++ source |
| Environmental consequences | Emissions, materials, water, scientific outcomes | External observations and models |

A valid transaction alone establishes neither a valid scientific result nor an environmental benefit. A reference decoder alone establishes no correspondence with a deployed decoder. Checkpoints, implementation assumptions and external service trust must be recorded separately.

Source candidates: src/wallet.cpp, src/main.cpp, src/main.h, src/util.h, src/kernel.cpp. Exact functions and premises will be registered in 001b.
