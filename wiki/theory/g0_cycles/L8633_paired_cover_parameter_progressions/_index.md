---
name: theory/g0_cycles/L8633_paired_cover_parameter_progressions
desc: "An exact C=2 right-T cylinder cover lifts to a dyadic progression of parameters when every leaf's division price is paid at the least positive representative."
id: L8633
statement: |
  Consider the C=2 right-T negative entrance e=24m+3, m>=1,
  Y=(2^e*(17X-2)-103)/17 with positive ordinary odd X and left
  phase B or T. At some m0 suppose a finite complete native left
  cylinder tree has leaves w, each of division sum A_w and input
  residue r_w modulo 2^(A_w+1), forcing a right grammar failure
  after the initial 16m0+1 pure rows and a recorded right tail.
  Put b=max_w max(0,A_w-5), P=2^b, and let m_min be the least
  positive m congruent to m0 modulo P. On a leaf let j_w count
  initial twos, or its whole length if it contains no one, and put
  Q_w=sum(recorded right tail)-1-2j_w. If every leaf satisfies
  11(24m_min+3)-5Q_w>80 and, for the maximum leaf depth D,
  16(24m_min+3)-10D>80, then the same cover confines all native
  paired continuations through their forced grammar failure for
  every positive m congruent to m0 modulo P and every ordinary X.
  The declared 46-parameter, two-phase certificates satisfy these
  conditions and yield the 31 disjoint both-phase classes listed
  in the proof. No coverage of the complementary classes is claimed.
status: proved
tier: 0
depends_on: [L8629, L8631]
created: 2026-10-29T10:40:00Z
updated: 2026-10-29T10:53:49Z
---

# theory/g0_cycles/L8633_paired_cover_parameter_progressions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8633_paired_cover_parameter_progressions/_proof|_proof]]: An exact C=2 right-T cylinder cover lifts to a dyadic progression of parameters when every leaf's division price is paid at the least positive representative.

[[theory/g0_cycles/L8633_paired_cover_parameter_progressions/evidence/_index|evidence/]]: Exact arithmetic replay for L8633.

***

**Standing.** Author-recorded proof, tier 0, in [_proof.md](_proof.md). No independent verification, universal seeded bound or nontrivial-cycle exclusion is claimed.

**Dependency roles.** [[theory/g0_cycles/L8629_first_left_one_interfaces/_index|L8629]] supplies the literal C=2 right seam and first-one coordinates. [[theory/g0_cycles/L8631_paired_first_one_division_budget/_index|L8631]] confines every prefix whose actual division price passes the displayed inequalities.

The [[research/g0_cycles/nonone_returns/seeded_resets/paid_windows|division-budget argument]] and
[[research/g0_cycles/nonone_returns/seeded_resets/residual_covers|residual-cover account]] explain the use and the
remaining source-conditioned gap. An ordinary open pair supplies no closed
source conductor. Primitive source minimality is not invoked by this claim.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8633_paired_cover_parameter_progressions/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/seeded_resets/evidence/_index|shared evidence account]] states the complete
checked domains. The program reconstructs its certificates and witnesses;
saved output is not an input. The symbolic argument supplies the infinite
quantifiers, with any finite residue exhaustion explicitly identified.

## Roadmap

The stated result is complete at
author standing. The remaining residual branches and cumulative height price
are open in the [[research/g0_cycles/nonone_returns/seeded_resets/residual_covers|continuation argument]].
