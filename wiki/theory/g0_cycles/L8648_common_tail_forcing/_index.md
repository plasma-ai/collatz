---
name: theory/g0_cycles/L8648_common_tail_forcing
desc: "Shared tails refute short residue bounds on rational crossing excursions; retaining their actual forcing repairs the fixed-prefix family."
id: "L8648"
statement: |
  Put alpha0=2222222211221, beta0=1221122222222, and let tau be
  the exponent word of the paired labels 0^z 2^(3r). The positive native
  rational cycles W=alpha0 tau beta0 tau at (r,z)=(13,16),(35,43)
  are primitive paired cycles in the seven count residual. Their excursion
  at cuts 0 through 13 crosses at debt 3 with seed carry strictly between
  1 and 2. At cut 12, 2<M<3 and R_13=5461, but the upper bound
  Bstar=2X(2^a-3^k)/2^a exceeds 13110 and 74071041241 respectively.
  Thus the seed-qualified rational bound R_m>Bstar fails for excursion
  row precision; division precision also fails in the second example.
  For any common tail with mu=2^A(tau)/3^K(tau) in [1,16/9), subtracting
  its actual half-word forcing gives M<Bpaid<385802291892751/89019090206720<5.
  More generally, no native positive-conductor word alpha0 tau beta0 tau
  is an ordinary positive unit 3x+1 cycle. These fixed-prefix results do
  not exclude arbitrary ordinary paired sources or prove L8647.
status: "proved"
depends_on: []
tier: 0
created: 2026-10-29T17:20:00Z
updated: 2026-10-29T17:20:15Z
---

# theory/g0_cycles/L8648_common_tail_forcing

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8648_common_tail_forcing/_proof|_proof]]: Exact shared-tail witnesses, the omitted forcing term, and a uniform fixed-prefix exclusion.

[[theory/g0_cycles/L8648_common_tail_forcing/evidence/_index|evidence/]]: Exact reconstruction of shared-tail counterexamples, formulas, and native signed controls.

***

**Standing.** Author-recorded proof, tier 0. The exact formulas and the
finite witnesses are proved in [_proof.md](_proof.md). No independent
review or formal verification is claimed.

Here $M=2X-Y$ at the final debt-one cut, $K=2k,A=2a$ are the source
counts, and $R_m$ is the least strictly positive residue of the rational
$M$ modulo $2^m$. The proof defines $B_{\rm paid}$ using forcing from
the same source. The rational seed carries in the counterexamples are
nonintegral; neither is an ordinary countercycle.

The [[research/g0_cycles/nonone_returns/retained_forcing/_index|retained-forcing argument]]
states the consumer and its remaining arbitrary-word supplier. The
[[research/g0_cycles/nonone_returns/source_ancestry/_index|ordinary-source ancestry argument]]
keeps L8647 at its actual-source scope.

## How to verify

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8648_common_tail_forcing/evidence/main.py
```

The [[theory/g0_cycles/L8648_common_tail_forcing/evidence/_index|evidence account]]
specifies the deterministic finite replay. The uniform conclusion follows
from the displayed formulas, not extrapolation from that replay.

## Roadmap

The fixed-prefix claim is proved at author scope. The missing theorem
selects enough actual forcing for arbitrary paired half-words while
retaining both conductors and the original ordinary source.
