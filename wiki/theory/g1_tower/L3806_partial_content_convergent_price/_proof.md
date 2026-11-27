---
name: theory/g1_tower/L3806_partial_content_convergent_price/_proof
desc: A proper source-bank cofactor enters the convergent target while the original source and endpoint-alignment prices remain fully charged.
tags: []
sources: []
created: 2026-10-28T12:50:00Z
updated: 2026-10-28T12:50:00Z
---

# theory/g1_tower/L3806_partial_content_convergent_price/_proof

***

## Reduction and common content

All banks are prime to six. The gcd conditions make u coprime to r;
if s>0 then g3^w b is odd, making u odd; if z>0 then w=0 and
3 does not divide g b, making u prime to three. Thus u/d is reduced.
The endpoint B_end=m_j+u/d=g3^w b/d is positive.

The ratio of the two global terms after the source prefix is eliminated is

```text
3^S_j U_e / (2^N_j B_end)
  = h3^(T+z-w)r / (2^(L-s)b).
```

Numerator and denominator on the right are coprime: h,r are odd,
b is prime to three and to hr. Hence the complete primitive direction is

```text
P=h3^(T+z-w)r,
Q=2^(L-s)b-P.
```

Q is odd and prime to three. In particular its evaluation is nonzero.
Equivalently, the outside common content of the global terms is exactly g:
`gcd(m_e,g b)=g gcd(h,b)=g`. This is a full-gcd computation, not separate
primewise cancellation. L3798's boundary convention therefore gives
W=P0 H(u/d)abs(Q), with no residual outside content omitted.

## The exact continued-fraction price

Put A=L-s>=1 and R=h3^B/2^A. For a proper convergent b/r, let b_minus/r_minus
be the preceding one and tau its next complete quotient. The representation

```text
R=(b tau+b_minus)/(r tau+r_minus),
abs(b r_minus-b_minus r)=1
```

gives `r abs(rR-b)=1/(tau+r_minus/r)`. Since Q=2^A(b-rR),

```text
1/(a_next+2) < r abs(Q)/2^A <= 1/a_next.
```

Now H(u/d)=d gamma=2^s3^z r gamma, so

```text
W=P0 3^z 2^L gamma/(tau+r_minus/r).
```

The prefix fraction U_e has reduced numerator 2^N_e m_e and denominator
3^S_e. Therefore P0>=(2^N_e)m_e by the same boundary-height estimate as
in L3800. The displayed necessary next-quotient inequality follows by
comparison with 2^((1-delta)N_j). Also W<2^(N_j-1) implies
`r abs(Q)<2^(A-1)/(m_e3^z)`; the usual elementary convergent criterion
used in L3800 then forces b/r to be a convergent. The final exact
convergent equals R and is excluded by the main-case gcd conditions.

Finally substitute `2^A b=Q+h3^B r` into u/d to obtain

```text
u/d = -m_j + m_e3^T/2^L + g3^(w-z)Q/(2^L r)
    = -m_j(1-U_e/U_j) + g3^(w-z)Q/(2^L r).
```

Thus the endpoint alignment gamma is coupled to the same positive history.
The next quotient cannot be selected and charged independently of it.

## Exact failure of an omitted endpoint charge

The retained source-one history at endpoint j=8 has N=223,S=177. At e=0,
s=156,w=z=0,g=m_e=1, a proper convergent has r=269732473121,
a_next=18641 and Q=-29347. Its exact numerator and price are retained
with the evidence. Replacing H(u/d) by d gives a pre-price satisfying
`pre_W^100<2^(99N)`, whereas the full price satisfies `W>2^N`.
The omitted alignment costs about 42.606 bits. Two further retained
witnesses at endpoints 16 and 32 obey the same exact comparisons.
The unchanged source and edge list reconstruct all three witnesses.

The finite proper-content formula box checks 1440 global primitive pairs,
including 480 with z>0. The endpoint-8 search tests g=m_e,1,gcd(m_e,m_j)
and gcd(m_e,t) for t=5,19,25,95 on both valuation axes. These choices
exhaust the divisors of m_5=475, but only selected divisors at other cuts.
No cheap center is found in that domain. The small improvement of one
screened proper-content candidate is not a cofinal theorem.

The exact formula is closed; joint cofinal selection of g, tau and gamma
remains open. Other denominator factors, saturated valuations and non-prefix
sources are not exhausted by this proposition. It proves no existence of an
infinite integer path and excludes no signed or multiplier-five cycle.


**Verification scope.** Author-recorded proof. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/evidence/_index|shared exact finite evidence]] checks the stated controls; it does not confer an independent tier.
