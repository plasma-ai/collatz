---
name: research/models_computation/nonlinear_divisibility_reserves/inverse_history/joint_arithmetic
title: "Joint arithmetic of one source and image"
desc: "Edge integers, exact joint cylinders, inverse lifts and quantitative stopping equivalences keep the actual root visible."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# Joint arithmetic of one source and image

***

Set p=243,q=128,lambda=p/q and alpha=log_2(lambda). The allowed
edge q t'=p t-d has d=8 at t=88 modulo 128, and d=9 at t=19.
Incoming d is (-128t) modulo 243 when it is 8 or 9. The predecessor
(128t+d)/243 strictly decreases positive t. Its actual root is s(t),
depth B(t), and chronological switch count r(t).

## One integer controls an edge

For an edge put M=(115t-d)/128. Then

```text
115t-d=128M,                 115t'-d=243M,
128M_(j+1)=243M_j+d_j-d_(j+1).
```

For a constant pair M_j is 0 modulo 128; an 8-to-9 change forces
59, and a 9-to-8 change forces 69. Incoming and outgoing data belong
to this one integer, but one does not determine the other. In particular
386520->733784->1393043->2644605 has digits 8,8,9 although the two
successive incoming defects are both divisible by 243. The chain
12888->24467->46449 has digits 8,9 and raw clock values 1366,1258,1256.
Its minimum switch payment is 2. The actual root is 12888, not 24467.

At consecutive switch positions tau_s with gaps a_s=tau_(s+1)-tau_s,
write M_(tau_s)=p^(a_(s-1)-1)m_s. Between switches the M recurrence
is homogeneous, hence divisibility by those powers of p holds. Iterating
across the next segment and cancelling yields

```text
q^(a_s)m_(s+1)-p^(a_(s-1))m_s=d_(tau_s)-d_(tau_s+1) in {+1,-1}.
```

The signs alternate, and consecutive m_s are coprime. This exact Bezout
chain does not give a bound uniform in an unbounded number of segments.

## A two-sided cylinder is one full-word cylinder

For W of length L write q^L t_L=p^L t_0-D_W. At a cut k, with prefix
V and suffix U, the central integer satisfies

```text
t_k=-D_V*(q^k)^(-1) mod p^k,
t_k=D_U*(p^(L-k))^(-1) mod q^(L-k).
```

The combined modulus is p^k q^(L-k). Substitution into
t_0=(q^k t_k+D_V)/p^k gives exactly

```text
t_0=D_W*(p^L)^(-1) mod q^L.
```

A central lift by p^k q^(L-k) is a source lift by q^L. The least positive
source maps to the least positive central representative: the image is
positive and below the central modulus, since the source is below q^L
and the affine correction is negative. This includes the cuts at either
end of a nonempty word. It supplies no independent probability or
codimension saving. It also does not exclude a lower bound on the
position of the combined residue using additional arithmetic.

## Last nonzero inverse lift is endpoint height in the least-residue regime

Suppose t<p^B and its actual inverse history has length B. At inverse
depth j the compatible residue is t mod p^j. There is no zero residue
when the history is nonempty. Its last nonzero base-p lift occurs at
kappa=floor(log_p t)+1. Consequently the zero tail B-kappa contains no
independent size coordinate beyond this endpoint height. Full digit
positions or their values have not been excluded as useful information.

Along a path from s to t_B the exact recurrence gives

```text
lambda^B(s-9/115) <= t_B <= lambda^B s.                  (1)
```

If that path were infinite with h=bitlen(s), then eventually t_B<p^B,
and its inverse zero tail would satisfy
B-kappa >= (7/log_2 p)B-h/log_2 p-1. This is a consequence of survival,
not a contradiction. Treating the last-lift index as a new reserve
simply returns the same height-versus-depth question.

## Quantitative implications, with necessity kept separate

With unspecified absolute constants, the following are equivalent:

- B(t)<=c log_2 t+C for all positive t and some c<1/alpha.
- The future allowed length L(s)<=K log_2 s+C for all positive s.
- The least positive source m_B admitting B blocks satisfies
  m_B>=C0*lambda0^B for some C0>0 and lambda0>1.

For the first implication, B(t_L)>=L and the upper bound in (1)
give (1-c alpha)L<=c log_2 s+C. Conversely L(s)<=K log_2 s+C
applied at an inverse root, together with the lower bound in (1), gives
c=K/(1+alpha K)<1/alpha. The least-source equivalence follows by taking
logs. A smallest source admitting B steps is itself a root, since a
predecessor would be a smaller source admitting at least B steps.

A common lower bound for R_*=bitlen(t^100)-200B+105r implies the first
condition: r<=B gives 95B<=100log_2 t+O(1), and 100/95<1/alpha.
This is a quantitative sufficient condition for GE_bin. Its necessity is
unknown. Bare exclusion gives m_B tending to infinity, not a proved
exponential rate; absence of a converse proof is not a strict-separation
theorem.

The evidence replays all 2046 words of lengths 1 through 10 and all
20480 cuts, including 3539 cuts on words avoiding 99. It also checks
18448 inverse-residue identities and 18434 raw clock edges. These are
finite tests of the stated identities, not an all-source growth bound.
