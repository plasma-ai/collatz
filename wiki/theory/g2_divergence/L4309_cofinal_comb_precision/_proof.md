---
name: theory/g2_divergence/L4309_cofinal_comb_precision/_proof
title: Proof of cofinal comb occurrence and primitive precision
desc: |
  An infinite binary residue tree gives chronological combs; an odd latest coefficient forces genuine relations and preserves dyadic precision after full content division.
tags: []
sources: []
created: 2026-10-26T18:15:00Z
updated: 2026-10-26T18:15:00Z
---

# Proof of cofinal comb occurrence and primitive precision

**Verification record.** Complete author argument for
[[theory/g2_divergence/L4309_cofinal_comb_precision/_index|L4309]], using
[[theory/g2_divergence/L4308_singleton_relation_coset/_index|L4308's exact singleton coset]].
No independent review or external arithmetic estimate is consumed.

## Chronological selection

Discard the finitely many cuts at or before $H$. Some residue class
modulo $2^K$ contains infinitely many of the remaining distinct values.
In its binary residue tree there is a node whose two children are
nonempty and one of whose children is infinite. To see this, follow
an infinite child at every level. If no such node existed, all values
would have the same residue modulo every power of two, hence would
be the same integer.

Choose one cut $\tau_0$ from the other nonempty child and retain
only the infinitely many later cuts in the infinite child.
If the split was at level $k\ge K$, all retained values have exact
contact $k$ with $z_{\tau_0}$. Repeat within the retained infinite
child: choose $\tau_1>\tau_0$ in the other nonempty child at a split
level $k'>k$ and keep infinitely many later cuts in its infinite child.
Choose two distinct later cuts $\tau_2<\tau_3$ there. Their contact
$k''$ is finite and satisfies $k''>k'$.
This gives exactly the stated adjacent contacts; every other pair has
the smaller intervening contact.

Common Collatz branches multiply a difference by an odd number and
divide it by two. Thus two unequal integer values with contact $v$
have exactly $v$ common future bits. At the next bit their parities
differ. Consequently the first split of all four isolates $\tau_0$
at shift $k$, and the first split of the last three isolates $\tau_1$
at shift $k'$.

Selection uses only members of the given set $T$. If these are shallow
pd cuts, their depths and their full future pd property are unchanged.
No density or bound on the chronological gaps was used.

## Genuine initial polynomials

For three distinct chronological cuts with values $w_0,w_1,w_2$, their
primitive balanced relation is, up to sign,

$$
c=\frac{(w_1-w_2,\ w_2-w_0,\ w_0-w_1)}
        {\gcd(w_1-w_2,w_2-w_0,w_0-w_1)}.
$$

Suppose their first split isolates the earliest cut at level $v$.
The last two value differences with the earliest cut have exact
two-adic valuation $v$, and their mutual difference has larger
valuation. The gcd has valuation $v$, so the coefficient at the
latest cut is odd.

At the complete initial scale $N$ equal to that latest time,
the first coefficient is

$$
\sum_i c_i3^{O_{\tau_i}}2^{N-\tau_i}.
$$

All terms except the latest are even; the latest is odd. The polynomial
is therefore genuine, with odd first coefficient. Apply this to
$(\tau_0,\tau_2,\tau_3)$ and to $(\tau_1,\tau_2,\tau_3)$.
Both are at scale $N=\tau_3$. Their first coefficients show that the
full generator $d$ and deleted generator $d_{\rm del}$ are odd.
The deleted affine columns have rank three, so L4308 gives $q>0$.

The full value-difference gcd has valuation $k$ and the deleted one
has valuation $k'$. L4308's minor identities yield

$$
q=\frac{g_{z,\rm del}d_{\rm del}}{g_zd},\qquad
I=\frac{d_{\rm del}}d=\frac q{\gcd(q,r)}.
$$

Since $d,d_{\rm del}$ are odd, $I$ is an odd integer and
$v_2(q)=k'-k$. The second identity implies
$2^{k'-k}\mid r$.

## Arbitrary exact precision in one genuine class

Let $e=k'-k=v_2(q)$. Write $q=2^e q'$ and $r=2^e r'$ with $q'$ odd.
For every $J\ge e$, solving

$$
r'+q'j\equiv 2^{J-e}\pmod{2^{J-e+1}}
$$

gives $v_2(r+qj)=J$ and ensures $r+qj\ne0$.
L4308 realizes every such coefficient by an actual integer relation
in the fixed initial class $d(Z-z_0)$.

Its first-failure polynomial is
$a(Z-z_0)+\epsilon(r+qj)W$, with $a$ odd.
The first coordinate of $W$ is even, so this polynomial has odd first
coefficient and odd full content. Its nonzero evaluation has raw
valuation $N+k+J$ by L4308; primitive division leaves that valuation
unchanged. Earlier shifted evaluations are zero.

This construction uses the same ordinary $z_0$ for every form. It does
not substitute a positive finite lift for an infinite source.

## A useful separate rank check

Write $P_t=3^{O_t}/2^t$ and $R_t=E_t/2^t$.
If a rational line has integer equation $uP+vR=w$, every actual prefix
on it obeys

$$
2^t(vz_t-w)=(vz_0-u)3^{O_t}.
$$

If $vz_0-u\ne0$, then $t\le v_2(vz_0-u)$. If $vz_0-u=0$,
a genuine line has $v\ne0$, and all its visited values equal $w/v$.
A nonrepeating orbit visits this value at most once.
Thus no rational line contains cofinally many affine prefixes of such
an orbit. The threshold may be large; this gives no height estimate.

## What remains open

For a primitive form $(A,B)$ with nonzero evaluation of valuation $M$,
the ordinary positive-integer consumer always gives

$$
2^M\le |Az_0+B|\le z_0(|A|+|B|).
$$

The theorem does not force $M-\log_2(|A|+|B|)$ to grow.
Its exact missing input is a selection estimate over moving comb banks
on the hypothetical divergent H2 history, after all odd content is
removed. A
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/optimization|globally-pd finite bank with least primitive odd cofactor 95]]
also shows that primitive pure powers need not occur in each bank.

The binary selection and parity arguments extend to odd multipliers.
They alone cannot distinguish $3x+1$ from $5x+1$.
The shifted $3x-1$ positive cycle has only finitely many distinct values,
so it fails this theorem's nonrepetition hypothesis; its vanishing
fixed-point forms remain excluded from the consumer.
