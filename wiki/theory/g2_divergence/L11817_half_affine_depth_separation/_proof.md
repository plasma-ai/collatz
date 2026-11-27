---
name: theory/g2_divergence/L11817_half_affine_depth_separation/_proof
title: "Half-affine outputs have unbounded depth at fixed input envelope \u2014 proof"
desc: "Two convergent ordinary families keep full input envelopes six and twelve while their strict smaller half-affine outputs have unbounded envelopes, despite arbitrarily long rising prefixes."
tags: []
sources: []
created: 2026-10-29T15:10:00Z
updated: 2026-10-29T15:10:00Z
---

# Half-affine outputs have unbounded depth at fixed input envelope — proof

***

Put $d(x)=v_2(x+1)$ and $D(x)=\sup_{t\ge0}(3d(T^t x)-2t)$ for the
positive shortcut map. The constructions below have known complete futures.
The negative cycles supply finite-word algebra; they are not outputs.

## An elementary ternary lift

For every $r\ge0$, $v_3(4^{3^r}-1)=r+1$. The base case is $4-1=3$;
the binomial expansion of $(1+3^{r+1}a)^3-1$ proves the induction step
when $3\nmid a$. It follows that $4$ generates all units congruent to one
modulo three at every modulus $3^h$. More explicitly, a solution $E$
modulo $3^{h-1}$ has exactly one lift among
$E,E+3^{h-1},E+2\cdot3^{h-1}$ at the next ternary modulus.
Hence for $c=5$ or $17$ and every $A\ge1$ there is a positive even $e$
with $2^e=-c\pmod{3^{A+1}}$. Write $u=(2^e+c)/3^A$; it is positive,
odd, and divisible by three.

## Fixed half-prefix

Let $j\ge2$, $K=3j$, choose $e$ with $2^e=-5\pmod{3^{2j+1}}$, and put
$$
u=\frac{2^e+5}{3^{2j}},\qquad n=2^{3j}u-5,\qquad m=\frac{n-1}{2}.
$$
Then $n=7\pmod{12}$ and $0<m<n$. Its first $K$ literal letters are
$(110)^j$. For $0\le i<j$ the three states in block $i$ are
$$
9^i2^{3(j-i)}u-5,\qquad
3\cdot9^i2^{3(j-i)-1}u-7,\qquad
9^{i+1}2^{3(j-i)-2}u-10.
$$
Their depths are exactly $2,1,0$. Each block has map $(9x+5)/8>x$ for
positive $x$, and its intervening odd steps increase the state. Thus
$T^t(n)\ge n$ for $0\le t\le K$. The endpoint is
$$T^K(n)=3^{2j}u-5=2^e.$$
Its entire remaining future is the halving chain to $1$, then the cycle
$1,2$. The prefix depths and this complete tail give $D(n)=6$.
Meanwhile the output has literal prefix $100$ and
$$
T^3(m)=3\cdot2^{K-4}u-1,
\qquad D(m)\ge3(K-4)-6=9j-18.
$$
The output is one fixed positive ordinary integer for each displayed source.

## Offset adapted to the first cycle

Let $w=11110111000$. The negative positive-three cycle has absolute phases
$$17,25,37,55,82,41,61,91,136,68,34.$$
Its affine word is
$$F_w(x)=\frac{3^7(x+17)}{2^{11}}-17.$$
Fix $j\ge1$, $K=11j$, and choose even $e$ with
$2^e=-17\pmod{3^{7j+1}}$. Put
$$
u=\frac{2^e+17}{3^{7j}},\qquad n=2^{11j}u-17,\qquad m=\frac{n-5}{2}.
$$
Again $n=7\pmod{12}$ and $0<m<n$. The literal prefix is $w^j$, ending
at $2^e$. Its phase depths are
$$4,3,2,1,0,3,2,1,0,0,0.$$
Indeed each state is $3^a2^{K-t}u-c_t$. In the last block the remaining
binary precision at each phase strictly exceeds $v_2(1-c_t)$; earlier
blocks have more precision. Thus these are the exact positive-source depths.
Every homogeneous prefix multiplier of $w$ is at least one, and its
complete multiplier is $2187/2048>1$. Positive carries give
$T^t(n)\ge n$ through $K$. The power-of-two tail proves $D(n)=12$.
The output has literal prefix $10000$, with
$$
T^5(m)=3\cdot2^{K-6}u-1,
\qquad D(m)\ge3(K-6)-10=33j-28.
$$

## Consequences and scope

The first family refutes every finite-valued bound
$D((n-1)/2)\le B(D(n))$ on all odd $n>1$. The second does the same for
$D((n-5)/2)$ on odd $n>5$. For any fixed horizon $H$ and proposed bound
$W$, choose $j$ so that the applicable $K\ge H$ and the output lower
bound exceeds $W$. Thus even retaining these necessary minimum residues
and forward non-descent through $H$ does not repair either bound.

All these sources converge and change with $j$. Neither a divergent
ordinary orbit nor permanent grand-orbit minimumhood is provided. There
is no assertion that the rising prefixes lack smaller joined originals.
The two conclusions do not exclude a bound obtained by choosing between
both offsets; the narrower two-offset counterexample belongs to the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/scope_limits|finite tests and their exact limits]].

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/whole_source_selection/affine_returns/evidence/_index|retained exact evidence]] checks the
ternary lifts, source prefixes and full known tails, and the literal
output depth witnesses. The proof above supplies the all-parameter result.
