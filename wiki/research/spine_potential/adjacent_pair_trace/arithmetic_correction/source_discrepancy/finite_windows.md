---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/finite_windows
desc: "Exact selected-pair boundaries and certified conductor corrections in the 27/31 and complete 115/57 windows, with both control maps."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/finite_windows

***

All notation and weights are those of
[[theory/models_computation/pair_trace/L7500_source_cylinder_boundary_identity/_proof|L7500]].
For each selected original term at time u, the immediate outside partner
is n=m+2^u. Its incoming prefix agrees through u, its height differs by
3^{o_u}, and its time-u parity is opposite. The identity

```text
epsilon_u(m)F_u(m)
 = epsilon_u(m)(F_u(m)-F_u(n)) + epsilon_u(m)F_u(n)
```

does not give n an original-start weight. It exposes an outside boundary.
The far-partner value F0_u(m) is separately given by L7500.

## The three windows

| N,t,H | S_N(H)=C_N(H) | mu_A | mu0 | Sum of far-partner terms |
| --- | --- | --- | --- | --- |
| 16,6,22 | 2 | 5199/8192 | 5199/8192 | 11185/8192 |
| 16,6,55 | 2 | enclosure below | 3035157975289/2^46 | 137702330380039/2^46 |
| 2^27,231,259 | 57 | 6906937107/2^27 | 6906937107/2^27 | 743473389/2^27 |

At N=16,H=22, the live cuts are q_31=8 and q_27=10. Their incoming
reference masses are respectively 1627/8192 and 893/2048. All 26 selected
pair variations vanish, but the remaining boundary sum is 11185/8192>0.
Thus a zero variation is not a zero signed defect.

At N=16,H=55, exact rational enclosures are

```text
6696702542651/2^47 <= mu_A <= 1677723587855/2^45,
-320289200421/2^46 <= (S_N(H)-C_N(H))-(mu_A-mu0)
                  <= -626386592073/2^47.
```

The conductor correction lies between approximately -0.004552 and
-0.004450. In particular it is strictly negative. The defect S_N(H)-mu_A
lies strictly between 1.9523162276814 and 1.9524170665478, whereas the
far-partner sum is 1.95686781097548.... The latter is not exactly the
whole defect.

All 91 immediate partners have the corresponding homogeneous value.
Eighty-nine pass the elementary agreement certificate below; the remaining
two are certified by coincident rational grid bounds. Hence their sum
equals the far-partner sum exactly. Subtracting this exact sum from the
defect gives the displayed enclosure for the aggregate pair variation;
summing separate error bars gives a weaker enclosure.

For N=2^27,t=231,H=259, a full census of the original interval leaves
115 starts at time 231 and 57 at time 259. Every original selected term
and immediate partner passes the agreement certificate: all 2,044 pair
variations vanish. The complete census is rerun by the evidence entry
point; retained survivor rows alone would not certify completeness.
This window uses t=231, while the full-conjecture fixed-cut reduction
requires t=h_N; the finite test does not replace that quantifier.

## Certificate arithmetic

The homogeneous fair reference is counted by dynamic programming in the
odd count, with every prefix tested using exact integers 3^{o+b} and
2^{u+i}. For an incoming height x at time u, set

```text
factor = (x*2^u/(3^o*m))*((3*m+1)/(3*m))^l.
```

The reference height is at least m before any first possible disagreement
with homogeneous survival. Each odd branch therefore adds a relative
factor at most 1+1/(3m). Induction bounds its height relative to the
homogeneous height by `factor`. If every reachable homogeneous value
Lambda=3^{o+b}/2^{u+i}<1 satisfies Lambda*factor<1, no first disagreement
can occur. The test checks all 0<=i<=l and 0<=b<=i with exact Fractions.
The finite-window implementation also checks actual first-dip agreement
before using this optimization; it does not assume it for arbitrary starts.

When that sufficient certificate is inconclusive, the reference is enclosed
on grid points m*k*2^e/M, with M<=k<2M, 0<=e<=L and M=8192 in the
reported windows. Each rational child is bracketed by integer division.
For a child below m both bounds are zero. Monotonicity of p_l in height
allows floor values for lower bounds and ceiling values for upper bounds.
Induction through the fair recurrence proves the enclosure. States at
least m*2^l survive l further steps under either +1 branch and therefore
have exact probability one; this justifies the finite grid's top boundary.
The word counts at depth l are integers divided by 2^l. A horizon guard
L<=61 ensures all counts fit uint64, including sums before the top boundary
is reset. No floating-point inequality is used in a certificate.

There are 1,377 comparison cases against direct exact rational recursion,
using m in {3,5,27}, query heights m*k/7 for 6<=k<=56, and 0<=l<=8.
These checks test implementation, while monotonicity and the recurrence
justify the enclosures mathematically.

## Spatial and temporal boundaries

The evidence verifies 1,272 complete cylinder identities on
(N,t,H)=(16,1,13),(32,1,13),(64,2,14),(16,6,22). These return-rule
examples have no spatial cut or killing jump within a multi-point cylinder;
they are not claimed to exercise nonzero jumps of those masks.

A separate allowed-cut example makes the cut boundary nonzero. At
N=16,t=0,H=8,u=1 choose q=1,2 alternately on the odd starts
17,19,...,31. Both cuts lie in the permitted range of L7000, but this is
not the first-return rule of L7001. Exact branch counting gives a signed
sum -85/128, variation -3/128 and cut boundary -41/64. Omitting the
last term makes the formula false. The general proof of L7500 covers
the actual return rule regardless of this choice of finite test.

The time-entry masses for the actual 16,6,22 window are the two positive
fractions above. They sum to mu_A and cannot be silently discarded when
combining time rows.

## Controls at the failing links

For control maps, define C_N(H)=#{m in R_H:sigma_m>H}; this agrees with
the full-interval count for +1 multiplier three, but need not for a
negative offset. Homogeneous signed terms continue through H-1 even when
the actual path is already killed. With these conventions the exact
split holds for both controls.

**3x-1.** The cycle 5,7,10 has word 110 and coefficient multiplier 9/8.
Every coefficient prefix from 5 expands. At N=4,t=4,H=14,

```text
S=C=1, mu_A=19/256, mu0=15/128,
S-mu_A=237/256, conductor correction=11/256.
```

Fixed-t reference decay persists. The physical reference is bounded by
the +1 reference from the same revealed height, and the height-growth
bound used in L7000 remains valid. Homogeneous decay also follows directly:
for small s>0 its quarter-cut majorant has exponential factor
(3/2)^(s/4)*((1+3^s)/2^(s+1))^(3/4)<1, because its logarithmic derivative
at zero is (5*log(3)-8*log(2))/8<0. The surviving source 5 forces C>=1,
so the homogeneous supplier fails as mu0 tends to zero. This control
preserves the identities and decay while defeating the arithmetic bound.

**5x+1.** The cycle from 13 is
13,33,83,208,104,52,26,13. Its first coefficient dip is at time 7,
with period multiplier 125/128, but the positive integer never descends
below 13. For t=5 and H>=9 its first-return cut is q=6, where actual
relative height is 2 and homogeneous relative height is 125/64.

Let Z be a homogeneous fair reference with step multipliers 1/2 and 5/2.
The process Z^(-1/4) is a nonnegative supermartingale, since
(2^(1/4)+(2/5)^(1/4))/2<1. One exact way to see strictness is
2^(1/4)<119/100 and (2/5)^(1/4)<4/5. Stopping at the first height
below one and at a finite horizon gives a hitting probability at most
Z_0^(-1/4). Passing to increasing horizons yields

```text
Pr(survive forever from 125/64) >= 1-(64/125)^(1/4)>0.
```

The physical reference dominates this homogeneous one. Therefore the
reference-decay link fails. At N=8,t=5,H=14,

```text
S=2, C=1, mu_A=375/256, mu0=329/256,
S-mu_A=137/256, conductor correction=105/128.
```

At H=20, mu_A=2899/2048, mu0=5259/4096 and the conductor correction
is 3557/4096. These computations do not assert that a square-root supplier
itself must fail for multiplier five; positive limiting reference mass
already blocks the extinction proof.

## Verification scope

The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/source_discrepancy/evidence/_index|entry point]]
reproduces the exact values or certified enclosures and writes every term
to disposable JSON. The finite data show what these proposed partners
do in the specified windows. They establish no universal prohibition on
other source-conditioned correctors, and no asymptotic theorem follows
from the displayed samples alone.
