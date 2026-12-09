---
name: theory/g0_cycles/L8636_high_debt_paired_fuel_positivity
desc: "Open positivity of the ternary-free fuel at current debt at least four, sufficient for seeded confinement."
id: "L8636"
statement: |
  Start at a native paired crossing seed (d,L,p,q), d>=3, L positive
  odd and 3L+1<2^d, with Y=2^d X+L for positive ordinary odd inputs.
  The phase grammar is B--1-->O1--1-->O2, B/O1/O2--2-->T, T--2-->B.
  Follow any finite native path whose first row makes L negative and
  whose intervening debts remain positive. At every resulting state
  (e,-M,pprime,qprime) with e>=4, let
  U=17M+h_pprime*2^e-h_qprime, h=(73,101,143,103),
  S=U/3^v3(U), lambda=log2(81/64)/6.
  Then 2e-log2(M)-lambda*log2(S)>0.
status: "open"
depends_on: []
created: 2026-10-29T13:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L8636_high_debt_paired_fuel_positivity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8636_high_debt_paired_fuel_positivity/evidence/_index|evidence/]]: Exact replay of the stated L8636 domain.

***

**Standing.** Open, with no verification tier. The conditional consumer and finite evidence below do not prove the statement.

The exact definition and initial reserve come from [[theory/g0_cycles/L8635_ternary_free_paired_fuel/_index|L8635]]. The implication to the seeded cone uses the finite exhaustive low-face proof below, not numerical extrapolation.

The [[research/g0_cycles/nonone_returns/fuel_packets/_index|fuel and complete-return argument]] states the route to the restricted ordinary-cycle exclusion and its remaining cumulative-price gap.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8636_high_debt_paired_fuel_positivity/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/fuel_packets/evidence/_index|shared evidence account]] gives exact domains, arithmetic and limitations. A successful finite replay confers no independent tier.


## Conditional consumer and complete low faces

Since $S\ge1$, the proposed inequality gives $M<4^e$ at every
current debt $e\ge4$. A first negative crossing entrance already
satisfies this cone.

A first exit from $M<4^d$ must have left exponent one: for left
exponent two, $M/2^d$ decreases below the larger of one and its old
value, while debt does not decrease. At the first exit's new debt $e$,
the carry recurrence gives

$$4^e\le M<3\cdot4^e+2^{e-1}.\tag{1}$$

For $e=1,2,3$, enumerate every odd $M$ in (1) and every phase pair.
At a state $(e,L,p,q)$, each possible inverse row has

$$d=e-a+b>0,\qquad
L_0=(2^bL-1+2^d)/3.$$

Keep it only when $L_0$ is an odd integer, the phase edges agree and
the forward native residue rule reproduces the row. Exhaust all these
inverse edges, merging repeated states. The complete results are:

| New debt | Starting faces | Largest component | Component-state visits |
|---:|---:|---:|---:|
| 1 | 64 | 12 | 119 |
| 2 | 272 | 37 | 715 |
| 3 | 1056 | 61 | 3515 |

No component contains a nonnegative carry predecessor. There is no
height or depth cutoff; the guard fails the program if enumeration does
not finish. These finite closed inverse graphs exclude every seeded
first exit at debt at most three. The open high-debt inequality
therefore implies
[[theory/g0_cycles/L8625_seeded_debt_height_bound/_index|the full seeded cone bound]].
That bound excludes a terminal row from debt one to zero, which needs
$M\equiv5\pmod8$ and $M\ge5$, and hence supplies
[[theory/g0_cycles/L8622_paired_fragment_return_order/_index|the conditional paired-order route]].
No converse or strict-weakness classification is asserted.

## First tests and remaining gap

The complete union of negative states from every seed of initial debt
$3,\ldots,14$ has 75381 states and 51285 edges. The stronger exact
predicate $M^{16}S<2^{32d}$ fails only at $(2,-13,O_2,B)$, outside
this statement's debt range. The 26 explicitly retained adverse seeds
of debts $19,\ldots,44$ have a complete union of 217119 states and
217071 edges, all passing that predicate. Forty actual states of the
[[theory/g0_cycles/L8632_seeded_small_carry_restart/_index|ordinary failed small-carry restart]]
also pass. These are finite tests, not a proof of the card.

The [[theory/g0_cycles/L8635_ternary_free_paired_fuel/_index|exact fuel law]]
leaves cumulative ternary precision loss unpaid in general.
The [[theory/g0_cycles/L8637_continuing_paired_fuel_packets/_index|complete paid packet]]
settles a specified infinite family but not arbitrary concatenations.
A uniform bound would also exclude the
[[theory/g0_cycles/L8638_auxiliary_minus_seventeen_cycle_obligation/_index|compatible auxiliary cycles]]
described there. Restricting a supplier to both actual antipodes of one
ordinary closed source may avoid that extra obligation; no such supplier
is proved here.

## Roadmap

- [ ] Prove positivity of the ternary-free fuel at every current debt $e \ge 4$ (accounting for cumulative ternary precision loss and arbitrary packet concatenations), or construct a counterexample.
- [ ] Alternatively, supply a restricted ordinary closed-source antipodal bound in [[research/g0_cycles/nonone_returns/fuel_packets/_index|the fuel-packets sketch]] that avoids the auxiliary cycle obligation of [[theory/g0_cycles/L8638_auxiliary_minus_seventeen_cycle_obligation/_index|L8638]].
