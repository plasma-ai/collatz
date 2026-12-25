---
name: theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/evidence
desc: |
  Certify the self-loop cutoff 3171 exactly, enumerate every
  self-loop below it with its admissible banks, and search commuting
  continuations from explicit sources against the valuation bound.
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/evidence

[[theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/_index|..]]

[[theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/evidence/main.py
~~~

Each mode takes a few seconds with the standard library and the
repository checker. The `--quick` flag drops the largest equal-clock
source and runs every other check in full.
All arithmetic is exact, in Python integers and fractions. The value
$\log_23$ is enclosed by $1054/665$ and $485/306$, each certified by
an integer power comparison, and $\ln2$ by partial sums of
$\sum 1/(k2^k)$ with a geometric tail.

**Checked.**

- The cutoff of the [proof](../_proof.md), Section 5: the inequality
  $\Phi(K)\ge0$, raised to integer powers, holds at $K=3171$, fails
  at $K=3170$, and its step is positive from $3171$ on. With
  $720/\ln2$ in place of $720$ the same comparison holds first at
  $K=3183$, the cutoff that the one-edge case of L3803 gives.

- The enumeration of the proof, Section 6, on which the claim rests.
  Every pair $(D,K)$ with $D\ge1$, $2\le K\le3271$, $3^D<2^K$ and
  $(2^K-3^D)^{1000}\le2^{951K}$ is found; the proof needs only
  $K\le3170$. The pairs with $D\ge2$ are compared with the listed 33,
  the largest $(46,73)$, and $D=1$ adds exactly $(1,2)$, $(1,3)$ and
  $(1,4)$. The program lowers $D$ and stops at the first failure; for
  $K\le300$ a scan of every $D$ gives the same pairs.

- The banks. For each of the 33 pairs the largest $b$ with
  $(2^K-3^D)^{1000}b^{1000}\le2^{951K}$ is computed. The values of at
  least five are compared with the table of the proof, and the banks
  one, five, seven, eleven and thirteen carry 33, 6, 4, 1 and 1 pairs.
  At the largest bank $2^{49K}b^{1000}<720^{1000}D^{13300}$ is checked.

- The nonzero branch. From the source $1+2^{60}$ with fixed point
  one ($P=-1$, $Q=1$, edges the 33 self-loops at bank one), and from
  equal-clock sources for the words $C=1$ at $(k,j)=(3,3)$, $(12,10)$
  and $(40,4)$, every continuation by edges with the same ratio
  $C/R$, banks prime to six and the floor is searched, up to a total
  clock above the bound. Each reached
  prefix satisfies $2^B(Qm+P)=3^E(Qb+P)$, and the largest $B$ is at
  most $v_2(Qb+P)-1$. For the fixed point one the bound $59$ is
  attained, so it cannot be lowered in general. The source for
  $(40,4)$ has $v_2(Qb+P)=163$; it is in the full mode only.

**Not checked.** The measure of L328 is an input and is not
recomputed. That no self-loop has $K\ge3171$ follows from it by the
proof; the enumeration tests this only through $K=3271$. The nonzero
branch is a proof for all sources, and the searches test its identity
and valuation bound on finitely many prefixes. The deductive steps are
on the proof page.
