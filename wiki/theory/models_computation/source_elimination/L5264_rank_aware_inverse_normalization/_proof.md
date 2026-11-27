---
name: theory/models_computation/source_elimination/L5264_rank_aware_inverse_normalization/_proof
desc: "Inverse-run and whole-block replacements retain integrality and decrease canonical rank, with explicit limits at large remaining odd depth."
tags: []
sources: []
created: 2026-10-27T00:40:00Z
updated: 2026-10-27T00:40:00Z
---

# theory/models_computation/source_elimination/L5264_rank_aware_inverse_normalization/_proof

***

Write E for the inverse map z -> 2z and O for z -> (2z-1)/3.
The macro I_a consists of a-1 E letters followed by O. All arguments
start at one positive integer. A nonintegral intermediate has negative
3-adic valuation; E preserves it and O lowers it. Thus final integrality
forces all preceding integrality. An integral inverse O from a positive
integer has input 2 mod 3, at least 2, and positive odd output. Every
I_a has this property. No positivity assertion about arbitrary rational
or 2-adic paths is being used.

For odd p, put nu=v3(p+1). The canonical fiber rank is

    rho(p) = (2/3)^nu (p+1).

It is the rank rho(pi(p)) in L5150; for an even value take its odd part.

## Shortening one run

At the selected position let z be the current positive integer, and let
k count that macro and all remaining odd inverses. If A is the sum of
the subsequent macro exponents, changing a to a' changes the terminal
value by

    D = 2^A (2^a-2^a') z / 3^k.

For P=2*3^(k+nu-1), a'=1+(a-1 mod P). The elementary identity
v3(2^(2m)-1)=1+v3(m), proved by factoring powers of 4, shows that
3^(k+nu) divides 2^(a-a')-1 when a>a'. Hence D is a positive integer
divisible by 3^nu. The new terminal p'=p-D is integral. The preceding
guard argument proves its positivity without presupposing D<p.
Moreover p'+1=0 mod 3^nu and the last inverse O makes p' odd. Therefore

    rho(p') <= (2/3)^nu (p'+1) < rho(p).

The unaltered case is equality. With the larger period 2*3^(k+nu),
D is divisible by 3^(nu+1), so the valuation remains exactly nu.
Successive replacements use the new endpoint's valuation; alternatively,
keeping the original nu throughout retains its lower bound and a
nonincreasing rank. This is a bound at each fixed odd depth, not on depth.

For an odd p, applying nu inverse O letters gives

    p_j+1=(2/3)^j(p+1), 0<=j<=nu,
    p_nu=rho(p)-1, v3(p_nu+1)=0.

These are legal positive integer steps. They add nu clocks and nu odds;
canonicalization must not silently retain the old incoming-depth budget.

## Why depth still matters

Each legal macro obeys I_a(m)+1 >= (2/3)(m+1). If a final head of
valuation nu pays a fixed threshold R and j macros remain, then

    m+1 < (3/2)^(j+nu) R.

At a position with k macros remaining this gives

    2^a m+2 < 2R (3/2)^(k+nu).

Also rho(p)>=2^(nu+1), since the positive integer p+1 is even and
divisible by 3^nu. Thus a paying endpoint has only finitely many possible
nu, but no bound on k follows. The admissible exponents grow at most
linearly with k+nu on a logarithmic scale, while the shortening periods
grow exponentially. For example, the exact-valuation shortening is
inactive whenever 2^(2*3^h+h)>2R*3^h, h=k+nu. This inequality holds
for all sufficiently large h. The smaller period has the same limitation.

## Whole-block replacement

For a forward word w of length r with k odd positions t_1<...<t_k,

    T_w(x)=(3^k x+A(w))/2^r,
    A(w)=sum_(i=1..k) 3^(k-i) 2^t_i.

Its inverse maps z to (2^r z-A(w))/3^k. Replacing its carry A by
B>A before a fixed inverse suffix of length l and odd count s changes
the final head by

    D=2^l(B-A)/3^(k+s).

The stated divisibility makes D a positive integer divisible by 3^nu.
If the complete replacement ends in inverse O, the preceding proof gives
an odd positive head, valuation at least nu, and a strict rank decrease.
No exact preservation of nu is required.

For k>=1 the extreme placements of k odd letters give

    3^k-2^k <= A(w) <= 2^(r-k)(3^k-2^k).

The carry span is strictly less than 3^k*2^(r-k). A positive difference
divisible by 3^(k+s+nu) is at least that modulus; hence
3^(s+nu)<2^(r-k) is necessary. A bounded block cannot absorb arbitrary
remaining odd depth in this safe divisibility class. Larger blocks and
different rank inequalities are not excluded.

## Controls and scope

For 3x-1 the forward affine carry is -A, so replacing A by a larger
carry raises the inverse head. For 5x+1 the inverse denominator and
normalization periods change to powers of five. Local normalization can
exist for either control without proving termination: the missing theorem
is selection of a paying word for every original. This result neither
rules out their cycles nor transfers 3x+1 guards to them.

The admissibility normalization is re-derived here; its inspiration is
[[../library/wirsching_1996_predecessor_sets_combinatorial_structure/_index|Wirsching's predecessor-set description]],
not an imported theorem about canonical rank. The exact rank extension
and its limitations are part of the argument above.
