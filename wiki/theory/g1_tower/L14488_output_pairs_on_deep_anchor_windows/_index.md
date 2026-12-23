---
name: theory/g1_tower/L14488_output_pairs_on_deep_anchor_windows
desc: |
  Consecutive deep anchor hops must use different pairs of
  output mantissa and gap up to an explicit length. Testing
  the next gap modulo eight cuts the leading count of pairs
  from 5MG/24 to 5MG/96 as both caps grow.
tags: []
sources: []
id: L14488
statement: |
  On the positive shortcut map T, write x+1=2^d m at a maximal
  odd-run start, m odd. One hop to the next such start has
  gap g=v_2(3^d m-1). Fix integers M,G>=1 and cap every touched
  mantissa by M and every gap by G. Put l=log_2 3, alpha=log_3 l,
  V=min(M,floor(3G/2)), c_g=2^g-1, v_g=v_3(c_g).
  Count pairs (mu,g) with mu positive odd <=M, 1<=g<=G and
  v_3(mu)=v_g. Write P for their number and P_2 for the number
  with g<=2. For each pair let e in {0,1} solve
  2^(e+g)(mu/3^v_g)=c_g/3^v_g mod 3. Let R count pairs with
  3^e mu=1 mod 8. Put B=min(P,1+P_2+R).
  Every capped stretch of B+1 consecutive hops with initial
  depth d>(G+log_2 M)/(l-1) satisfies
  2*3^(d-1)<V l^(B+1)(d+2 log_2(M+1)).
  Uniformly B=5MG/96+O(M+G). Without the depth hypothesis
  every such stretch satisfies d<=(5 alpha/96)MG+O(M+G).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L579
created: 2026-12-23T04:47:13Z
updated: 2026-12-23T06:31:56Z
---

# theory/g1_tower/L14488_output_pairs_on_deep_anchor_windows

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L14488_output_pairs_on_deep_anchor_windows/_proof|_proof]]: Reduce the incoming equality at three to determine depth
parity. Use the next equality at two before counting pairs.
A repeated pair separates the output depths exponentially.

***

**On a deep stretch, the output mantissa and gap determine the
parity of the next depth. That parity restricts the next gap.**

## Statement

Use $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$.
At the start of a maximal odd run write $x+1=2^d m$ with
$m$ odd. A hop goes to the next such start. Its gap is
$g=v_2(3^d m-1)$. Fix positive integer caps $M,G$ on every
mantissa including both endpoints and on every gap, respectively.

Put $\ell=\log_2 3$, $\alpha=\log_3\ell$,
$V=\min(M,\lfloor3G/2\rfloor)$ and
$c_g=2^g-1$, $v_g=v_3(c_g)$. Count the pairs
$$
 1\le g\le G,\qquad 1\le\mu\le M,\qquad
 \mu\text{ odd},\qquad v_3(\mu)=v_g .
$$
Let $P$ be their number and $P_2$ the count with $g\le2$.
For each pair choose the unique $e\in\{0,1\}$ with
$$
 2^{e+g}(\mu/3^{v_g})\equiv c_g/3^{v_g}\pmod 3.
$$
Let $R$ count pairs with $3^e\mu\equiv1\pmod 8$ and set
$B=\min(P,1+P_2+R)$.

For any $B+1$ consecutive capped hops the initial depth $d$
obeys
$$
 d>\frac{G+\log_2 M}{\ell-1}
 \quad\Longrightarrow\quad
 2\cdot3^{d-1}<V\ell^{B+1}(d+2\log_2(M+1)).
$$
Uniformly in the caps,
$$
 B=\frac{5}{96}MG+O(M+G),\qquad
 d\le\frac{5\alpha}{96}MG+O(M+G).
$$
The last bound needs no initial depth assumption.

## What it says

The contribution is an effective count of output pairs.

Along any family of such stretches with both caps tending to
infinity, $M\ge(96/(5\alpha)-o(1))d/G$. The exact pair count
and the implication apply also with one cap fixed. No escape
assumption enters the finite estimate.

## What it does not give

The asymptotic coefficient requires both caps to grow. The
stretch must be consecutive and long enough. This gives no
rate of clearance growth along the selected anchors of
[[theory/g1_tower/L428_shared_break_ledger/_index|L428]].

## What was on file and what is new

[[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579(iii)]]
counts triples with both mantissas, allowing
$\lceil M/2\rceil^2 G$ types. The
[[research/g1_tower/shared_break_ledger_l428/routes/depth_dlog_ruler/_index|depth congruence]]
restricts the outgoing gap modulo eight. Here the incoming gap and
the output mantissa determine the parity of the new depth.
This parity tests whether the next gap can be at least three. This is an elementary effective window count.
The coefficient $5/96$ describes this count only.

There are stronger single-hop estimates with other inputs.
[[theory/g1_tower/L610_two_run_hop_ceiling/_index|L610(3.1)]]
gives an explicit ceiling depending on $M$ alone under its
L591(A.4,C.2,C.3) hypotheses. Also the finiteness in
[[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|L13725(b)]]
at one hop and $c_0=1/3$ implies $d\le6\log_2 M+O(1)$ under
its inputs. Indeed the product of the reduced numerator and
denominator of the endpoint ratio is at most $M^2$, so larger
depths fall into its finite exceptional set. Neither comparison
is needed for the pair count.

**The search behind "new".** On 2026-12-23 the ledger, theory,
research and library cards were searched for L579, output
mantissa, mantissa bank and bank churn. The comparison also
covered the depth congruence and the bounded recycling routes.
No literature search was made.

## Standing

Proved at tier 0. Working notes on bounded recycling supplied
the repeated output pair argument and its count $P$. A separate
Gemini 4 Neon reader reported checks of the pair argument and
finite examples. Independence from the writer
and this author is unconfirmed. The card author derived the
finite estimate, added the adjacent gap restriction and derived
the asymptotics with both caps explicit. The earlier reading
does not cover this refinement.

**Dependency roles.** Tier 1
[[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579(i,ii)]]
provides the order of two modulo powers of three and the two
depth bounds used to propagate strict growth. Only the order
formula is used from part (i).

## How to verify

Read the [proof](_proof.md). Check the depth parity after
removing the common power of three, count the final hop
separately and retain the rounding errors in both caps.

## Roadmap

A longer sequence of consecutive gap tests would need compatible
depth residues beyond parity. Sparse returns also need control of
the intermediate depths.
