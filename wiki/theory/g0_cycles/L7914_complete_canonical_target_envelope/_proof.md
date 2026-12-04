---
name: theory/g0_cycles/L7914_complete_canonical_target_envelope/_proof
desc: "Every canonical target is dominated by one of finitely many explicit extreme words, giving exact complete phase bounds."
tags: []
sources: []
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T18:45:00Z
---

# theory/g0_cycles/L7914_complete_canonical_target_envelope/_proof

***

Legality gives q_i<=q_(i+1)+beta_i. If q_j=0, chaining along the
forward cyclic interval from i to j gives 0<=q_i<=Q_i^(j)<=B. The
vector Q^(j) is canonical and legal: its target word has letter B+1
at j and 1 elsewhere. Away from j the successive difference is -beta_i;
at j it is B-beta_j.

For the cyclic equation 2^alpha_i Z_(i+1)=3Z_i+f_i, unrolling from
any phase expresses D*Z_i as a strictly positive linear combination of
the t forcings. Since D>0, the periodic inverse preserves coordinatewise
order; a strict forcing inequality at any phase makes every solution
coordinate strict. Apply this to d*2^q_i<=d*2^Q_i^(j). Every canonical
row is dominated by an extreme row at any zero anchor. Since the extreme
rows themselves are legal canonical rows, their coordinatewise maxima
are the exact maxima over all rational target words. Explicitly, with
v^(j) the extreme word,

    E_i^max=max_j d*2^Q_i^(j)*rho(rot_i(v^(j)))/D.

For the simpler source bound, B>=1 follows from 2^a>3^t. Since q_i<=B,

    d*2^q_i<=d*2^B<=2^(B-1)*d*(1+2^H_i).

At a zero anchor the comparison of the first and last expressions is
strict. The positive inverse proves R_i<2^(B-1)S_i at every phase.

For an ordinary source and odd d, an exhaustive finite correction solver
may enumerate 1<=R_0<=floor(E_0^max), propagate
R_next=(3R+d*2^v2(R))/2^alpha by exact integer division, and retain
all phase bounds, periodic closure and min_i v2(R_i)=0. Literal target
edges and exact valuations are still required. These checks are sound;
the envelope proves that every canonical ordinary target is included.
For E_i=R_i-P_i its finite interval is

    1-P_i<=E_i<=floor(E_i^max)-P_i,
    Q_0-floor(E_0^max)<=k=Q_0-R_0<=Q_0-1.

The signed edge equations, E_t=E_0+U_0, and the full charge identity
are unchanged. For a primitive 2t source and t-word target, k cannot be
zero: equality would give a common odd value and identify deterministic
cycles of incompatible primitive periods. Every binary carry, including
the upper zero boundary at the enlarged bit width, must still be checked.

This argument uses real positivity and legal words, not ordinary source
integrality or its M conductor. The same order argument works for multiplier
5 with positive cyclic denominator. Negative forcing has no such positive
comparison. The theorem therefore supplies no distinction needed to prove
the ordinary unit supplier.
