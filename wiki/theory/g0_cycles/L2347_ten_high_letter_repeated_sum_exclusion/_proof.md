---
name: theory/g0_cycles/L2347_ten_high_letter_repeated_sum_exclusion/_proof
desc: "Local forcing transport, exact reset certificates, every finite fringe and the analytic tail."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:30:00Z
---

# theory/g0_cycles/L2347_ten_high_letter_repeated_sum_exclusion/_proof

***

The source has the odd reversal count $r\ge19$ by L2004. Every original phase is greater than one, since a positive $3x+1$ cycle containing one is trivial. Therefore the normalized sum $z=(l+B\sigma)/(B+1)$ is also greater than one. All source and Rhin qualifications are those of the linked claim card.

## 1. The same source and its two ordinary copies

Retain the original primitive ordinary positive forcing-one constant-height
source, beta=gamma^k, and the exact S,W at every phase. Gamma has primitive
length n, total b, and h high letters (alpha>H). Put B=2^H, c=B-1,
X=2^b, Y=3^n, G=Y/X<1. At each high cut i let the following stretch have
length m_i, total A_i, and affine numerator rho_i. Indices are cyclic in h.
The sum radius is R_i=c z_i, where z=S/(B+1)>1. In particular

```text
sum m_i=n, sum A_i=b, n+hH<=b<2n, n>hH.
```

The upper b bound is the product of 3+1/z_j<4 around gamma. The lower
bound counts the h letters at least H+1 and all remaining letters at least 1.

At any cut there are k distinct ordinary odd W values in (-R_i,R_i).
Distinctness is the original primitive-rank argument of L2346: equal W and
the common S give equal oriented original pairs at two different copies.

If k>=3, two copies agree on their first high flag. Their affine equations
through the second high have the same expression before the last sign.
Both final outputs are odd, so subtracting their pre-final-sign equations
gives

```text
2^(A_i+A_(i+1)+1) | W_u-W_v.
```

The two initial W values differ, and |W_u-W_v|<2R_i. Consequently EVERY
cut obeys

```text
A_i+A_(i+1) < log2 R_i.                         (1)
```

This two-flag pigeonhole statement is enough below. It needs neither a
complete enumeration of flag arrays nor a premise that the two copies
have the same complete flag row. It does need the ordinary W lattice and
the original primitive source; arbitrary rational returns do not supply it.

## 2. A local forcing bound, with exact transport

The same closed sum gives

```text
R_(i+1) = (3^m_i/2^A_i) R_i + kappa_i,
kappa_i = c rho_i/2^A_i.
```

If the terminal high exponent of the stretch is ell>=H+1, every suffix
contributing to rho_i has exponent at least ell plus its number of other
letters. Hence

```text
kappa_i <= c*2^(1-ell)*((3/2)^m_i-1) < (3/2)^m_i.       (2)
```

Forcing in one stretch is transported through all subsequent stretches.
Expanding the exact h-step radius return gives

```text
R_i < h/(1-G) * max_j [ (3/2)^m_j
                       * product_(j<v<i) (3^m_v/2^A_v) ],       (3)
```

where the product follows the cyclic interval after j up to i and contains
at most h-1 factors. This keeps the positions of the large stretches.

Normalize E_i=A_i/b and M_i=m_i log2(3)/b. Then

```text
E_i,M_i>=0, sum E_i=1, sum M_i<1, M_i<(8/5)E_i.
```

Both rational logarithmic enlargements follow from 3^5<2^8:

```text
log2(3)<8/5,   log(3/2)/log(3)<3/8.
```

Define the explicit upper-envelope numbers

```text
T_i = max_j [ (3/8) M_j + sum_(j<v<i)(M_v-E_v) ],
epsilon = log2[h/(1-G)]/b.
```

Thus (1) and (3) imply

```text
E_i+E_(i+1) < T_i+epsilon.                       (4)
```

The envelope is not a free choice of h radii. Directly from its finite
maximum, and using sum(M-E)<0, it satisfies

```text
T_(i+1) = max(T_i+M_i-E_i, (3/8)M_i).             (5)
```

The potentially extra full-cycle term is smaller than its local source,
which proves (5) also across the last index. At least one step uses the
second term: if every step used only the first, summing the equalities
would give sum(M-E)=0. All T_i are nonnegative.

## 3. A finite exact certificate

For each nonempty subset of stretches, call its members resets. Relax strict
inequalities to weak ones and impose the following linear constraints:

```text
E,M,T,epsilon >=0;
sum E=1; sum M<=1; M_i<=(8/5)E_i;
E_i+E_(i+1)<=T_i+epsilon;
T_(i+1)<=(3/8)M_i                         at a reset;
T_(i+1)<=T_i+M_i-E_i                      otherwise.
```

For the actual envelope, choose a maximizing term in (5), including at
least one reset. Thus every actual source falls into one of these finite
linear systems. Branch dominance is not assumed by the relaxation; omitting
it only enlarges each system.

Exact rational dual vectors prove the following bounds for EVERY reset set:

| h | nonempty masks | rotation representatives | lower bound on epsilon |
|---|---:|---:|---:|
| 4 | 15 | 5 | 25/104 > 1/16 |
| 5 | 31 | 7 | 15925/79048 > 1/16 |
| 6 | 63 | 13 | 125/1032 > 1/16 |
| 7 | 127 | 19 | 590125/5384072 > 1/16 |
| 8 | 255 | 35 | 625/9256 > 1/16 |
| 9 | 511 | 59 | 22433125/352705608 > 1/16 |
| 10 | 1023 | 107 | 3125/79048 > 1/32 |

The shared `transport_duals.json` evidence asset retains the 245 rational vectors for all h=4,...,10,
with exact rational entries.
the evidence entry point regenerates every system independently of the proposer,
checks that every nonempty mask has its rotation representative, and checks
all signs and coefficient inequalities using Fraction arithmetic. It uses
neither SciPy nor NumPy. For Ax<=d, sum E=1, x>=0, each certificate has
mu<=0 and scalar nu with

```text
A^T mu + nu*(sum-E row) <= objective(epsilon).
```

Therefore epsilon>=mu.d+nu, which is the displayed rational lower bound.
The optimizer only proposed vectors. Its floating-point optimality and
infeasibility reports are not premises. Cyclic rotation preserves every
constraint and the objective, so the representative coverage is exact.

## 4. The forcing-one error is smaller for every admissible n

For H>=35 the contrary uniform bounds are

```text
epsilon<1/16 for h=4,...,9;
epsilon<1/32 for h=10.                           (6)
```

At a fixed n, epsilon decreases with b. Set
b0=max(bit_length(3^n), n+35h); if b0>=2n there is no source. For all
35h+1<=n<=4000 the checker verifies, with p=16 for h<10 and p=32 for h=10,

```text
h^p X^(p-1) < (X-Y)^p.
```

There are 3860,3825,3790,3755,3720,3685,3650 checked pairs respectively,
26285 in total, with no exceptions. This is exactly epsilon<1/p, after
raising to the integer power p.

For n>=4000, the held L328 consequence X/(X-Y)<541 n^(133/10) reduces
the same comparison to

```text
3^(10n) > (541h)^(10p) n^(133p).
```

The checker verifies the base n=4000 for all seven cases. The logarithm of
the ratio has positive derivative 10 ln(3)-133p/n, since ln(3)>1 and
10*4000>133p. This proves the infinite tails. It is not extrapolation
from a cutoff. Larger H only strengthens b0 and the lower bound on n.

Equations (4)--(6) contradict every k>=3 source with h=4,...,10.
For h<=9, k=2 cannot have r>=19. For h=10,k=2 the odd lower bound on
r forces r=19: there is exactly one zero among the twenty high flags.
Choose a cut whose omitted final high column contains this zero. The
first h-1 flags of both copies are then all ones, contradicting L2346's
full-copy injectivity, which uses the qualified forcing-one R_i<X bound.

For h=1,2,3, L2346 gives k<=1,2,4 and hence odd r<=1,3,11. Therefore every
repeated-sum target source has h>=11. This proof requires no enumeration of flag arrays. The primitive-sum
branch still has h>=r>=19. A supplier SH_10
would now suffice for the repeated branch; SH_18 still suffices for the
primitive branch. Neither supplier is proved or assumed here.


## Scope and controls

For multiplier $p\ge3$ and forcing $f>0$, the local forcing estimate becomes

$$\kappa_i<\frac{f}{p-2}(p/2)^{m_i}.$$

Indeed the suffix sum is bounded by $fc2^{1-\ell}((p/2)^{m_i}-1)/(p-2)$ and $c2^{1-\ell}<1$. For $p=3$ this adds $\log_2(f)/b$ to the error; also the product bound becomes $b<n\log_2(3+f)$ when all normalized phases exceed one. Thus the forcing-one fringe cannot be applied to these controls. For $p=5$, neither the coefficient $3/8$ nor the bound $8/5$ is valid. Positive $3x-1$ cycles have negative forcing and the opposite sign of $1-G$; negative $3x+1$ cycles fail source positivity. The local transition has no closed sum premise.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/relaxations|The exact failed relaxations]] distinguish ordinary sources from rational fixtures and show why this result does not resolve the primitive-sum branch. The finite certificates check the displayed rational systems, not a numerical approximation to source dynamics.
