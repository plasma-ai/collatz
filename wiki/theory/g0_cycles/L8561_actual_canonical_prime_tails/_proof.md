---
name: theory/g0_cycles/L8561_actual_canonical_prime_tails/_proof
desc: "Width-independent actual binary tails, logarithmic-onset ternary tails, and simultaneous logarithmic branches."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:10:00Z
---

# theory/g0_cycles/L8561_actual_canonical_prime_tails/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/conventions|the literal PS law, canonical recipes, actual normalization and retained-constant conventions]]. Every probabilistic statement includes recipe realization in its event; no conditioning on actual heights or branches preserves the product law.

The proof uses [[theory/g0_cycles/L8560_global_canonical_content/_index|L8560 supplies its stated input]].

These are bounds for a **fixed canonical recipe**: fixed labels, coefficients,
and height pattern, with its realization included in the event. They are not
a union over arbitrary integer vectors. One prime is charged at a time.

Cut after the form's own largest circular gap, at least K/3 rows. Complete
PS blocks have fixed exponent sum and row count. Fixing the label-containing
blocks therefore fixes R2 without exposing intervening complete blocks.
This measurability fact is essential below.

### CB: actual binary tail

**Author argument.** For an absolute C and 200<=r<=K/4,

    Pr(recipe realized, T!=0, v2(DT)>=r) <= C*2^(-r/12).   (CB)

There is no coefficient-width subtraction in the exponent. Formal constants
and shifted values cannot meet r, by L8560 and L2328. Put k=v2(R2).

If k<r/2, condition on the whole support arc and apply L2326 on the
complement at precision p=floor(r/2)-20. This fits in the K/3-row gap.

If k>=r/2, w<=13 is impossible because its ordinary leading content is at
most 86. Thus w>=14, the last coefficient is the even highest-state one,
and L8560's S,v,H0 notation applies.

* If S!=v, k=min(S,v), so S,v>=r/2. The last term vanishes modulo 2^p.
  Transport the first two terms backwards to x_j. Their coefficient there
  is a binary unit: the second coefficient is odd, and the first acquires
  a positive power of two. Condition on f..j, leaving j..l fresh. A fixed
  residue of x_j modulo 2^p is forced; the gap supplies the future bits.
* If S=v<=4, w>=14 gives S_total>v2(H0), so k=v2(H0)<=w+6. In fact
  w>=r/2-6>=94. Height growth gives S_total>(5/3)(w-2), hence
  A_j-A_f=S_total-S>w+6>=k. Collapse the terminal pair backwards:

      T=gamma_f*x_f+(H0/3^(l-j))*x_l+C_(j,l).

  H0 vanishes modulo 2^p and gamma_f is odd. Fix j..l, leaving f..j
  fresh. The forced residue is at x_f.

The 20-bit margin covers fixed endpoints and the bounded closing. Each
layout uses the atom C_a*2^(-p/6); their union proves CB. Internal case
selection depends only on label blocks, coefficients, and exponent sums,
not on fresh complete-block choices. An impossible height recipe contributes
nothing; otherwise realization is dropped only after it justifies the stated
deterministic length inequality.

### CT: actual ternary tail

**Author argument.** Put kappa=1+floor(log_3(max(1,w))). For

    max(4000,1000*kappa)<=r<=K/4,

an absolute C satisfies

    Pr(recipe realized, T!=0, v3(DT)>=r) <= C*2^(-r/400).  (CT)

Its logarithmic width onset is explicit; it gives no effective onset for a
later Evertse application.

Every canonical coefficient has ternary valuation at most kappa. Use
v3(2^n-1)=0 for odd n and 1+v3(n/2) for even n; dividing by g cannot
increase this. Pair and fallback coefficients are units at three. Three
primitive canonical coefficients are pairwise coprime.

If k=v3(R2)<r/2, use L2326's complementary past cylinder. If k>=r/2,
the first coefficient must be divisible by three and the other two are units.
A unique minimum would give k<=kappa unless j-f=v3(gamma_f)<=kappa.
In this tie put

    H1=gamma_f*2^(A_j-A_f)+gamma_j*3^(j-f),
    R2=2^(A_l-A_j)*H1+gamma_l*3^(l-f).

H1=0 is the shifted-state exception, excluded already. Always

    v3(H1)>=min(k,l-f).                                  (T1)

L2328 gives alpha*k<=7b+32 with b<=max(1,w), so w>=r/10 for r>=4000.
At a state at least one, a PS row changes log2(x) by less than five in
absolute value. Thus L=l-f>(w-1)/5>=r/60. The gap j..l has at least
L-kappa>r/64 rows. Set p=floor(r/100)-20. By T1, H1 vanishes modulo
3^p. Collapse the initial pair forwards:

    T=(H1/2^(A_j-A_f))*x_f+C_(f,j)+gamma_l*x_l.

The last coefficient is a unit. Fix f..j and label blocks; a fixed residue
of x_l modulo 3^p is forced. The j..l interval supplies the fresh past
rows, after endpoint and closing losses. Its atom is C_a*2^(-p/4), proving
CT. R2 was fixed by endpoint blocks, not by this fresh interval.

The exact tests below check full closed-source congruences. They also show
that a partial fifth ternary digit need not expose another block choice.

## Simultaneous actual branch truncation

**Consequence of the two actual prime tails.** For each fixed p>0 there is A_p, for example
A_p=400(p+8), such that, for sufficiently large PS periods K, outside a set
of probability O(K^(-p-5)), every nonzero original canonical form satisfies

    s,t <= r_K := ceil(A_p*log2 K).                       (GT)

The same argument includes the original primitive pair family. This is a
simultaneous statement over actual realizations, not an assertion about
arbitrary integer coefficient vectors.

For a fixed row, the completed-block exponent sums are deterministic. Its
partial exponent sum varies by at most two, log2(x0) by less than log2(3),
and the positive phase correction by less than one. There are at most six
possible floor heights per label. For any triple, six orderings and these
height possibilities give an absolute number of candidate canonical vectors.
Thus there are at most C*K^3 fixed recipes, including fallbacks and inactive
label reductions. Their widths are O(K). In particular CT's onset is
O(log K), and r_K<=K/4 eventually. Apply CB and CT to each recipe, retaining
its realization in the event, and union bound:

    Pr(any s or t > r_K) <= C*K^3*2^(-r_K/400).

This costs no independence between primes, forms, or heights. The actual
normalizing units therefore have rational height K^O(1), and their candidate
branches number O((log K)^4) for a pair. GT is useful for a global reduction;
the smaller height-dependent thresholds of L8567 remain better for local
probability estimates.

## Verification and limits

This is an author-recorded argument. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|exact finite checks]] validate their declared finite domains only. No finite pass proves the probability limits, the external premises, or L526.
