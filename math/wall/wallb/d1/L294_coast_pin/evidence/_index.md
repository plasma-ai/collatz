---
name: wall/wallb/d1/L294_coast_pin/evidence
desc: |
  Machine evidence for L294: pin and mirror arithmetic (exhaustive
  to k = 3000, a = 2000), the 148-coast census pin with the forward
  cone, the in-vivo pin at all 128 realized coasts (zero skips),
  chain anatomy/exit parity/conversion at all 71 maximal chains,
  engineered zero-storage zones and planted-deep mirrors, the cone
  with the off-coast negative control, and the (III) classification
  datum. 13 checks + 1 data line, exact integers; quick ~0.5 s,
  full ~0.8 s, exit 0 = green.
tags: []
sources: []
created: 2026-07-24T01:51:18Z
updated: 2026-07-24T01:51:18Z
---

# wall/wallb/d1/L294_coast_pin/evidence

[[wall/wallb/d1/L294_coast_pin/_index|..]]

[[wall/wallb/d1/L294_coast_pin/evidence/main.py|main.py]]: Exact
integer verifier (13 strict legs + 1 data line): the CP0 pin and mirror
arithmetic exhaustively to k = 3000 / a = 2000, the windowed coast census
(148 in full mode) with the FN-ii forward cone, the pin
v(first pd) = floor(2k/3) exact at every realized coast, chain anatomy, exit
parity, and conversion at every realized maximal chain, engineered
zero-storage zones and planted-deep mirror exits to ~2^186, the general cone
at every realized odd-pd pair with the off-coast multi-depth negative
control, and the CP4-(III) classification datum. Full mode pins the
committed author-battery figures exactly; `--quick` relaxes counts to floors.

***

main.py is self-contained on the shared tools harness; full mode
pins the committed author-battery figures exactly, --quick relaxes
counts to floors and truncates DEEPTOP. Verifier coverage of the
same terrain (an independent battery about 3x this size,
planted-mirror and entry-independence attacks to j = 32) is
independent of this estate.
