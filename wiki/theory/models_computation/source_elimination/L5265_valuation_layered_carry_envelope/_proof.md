---
name: theory/models_computation/source_elimination/L5265_valuation_layered_carry_envelope/_proof
desc: "A finite maximum-carry recurrence decides canonical-rank payment at fixed incoming clock and odd count."
tags: []
sources: []
created: 2026-10-27T00:40:00Z
updated: 2026-10-27T00:40:00Z
---

# theory/models_computation/source_elimination/L5265_valuation_layered_carry_envelope/_proof

***

Use the carry and rank conventions of L5264. The first forward letter
O ensures that any integral inverse image is an odd head. Final
integrality from a positive integer implies every literal guard and
positivity. A residue table here represents actual finite words, not an
arbitrary relaxation of their carries.

Appending E keeps A unchanged. Appending O to a word of length r-1
changes A to 3A+2^(r-1). Thus

    M_(r,k,nu)(c) = max(
        M_(r-1,k,nu)(c),
        3 M_(r-1,k-1,nu)((c-2^(r-1))/3) + 2^(r-1)).

The second term is present only if c=2^(r-1) mod 3; its argument is
taken modulo 3^(k+nu-1). Out-of-range entries are absent. The base
word O has r=k=1 and carry 1. Each branch preserves order on carries,
and the O branch uses exactly the preceding modulus. This proves the
recurrence without losing an eligible maximum.

For a positive meeting z, the congruence

    A=2^r z+3^k mod 3^(k+nu)

is equivalent to p=(2^r z-A)/3^k being integral with
p+1=0 mod 3^nu. Such a head is positive and odd by the word guards.
For the maximum A_nu,

    rho(p_nu) <= (2/3)^nu(p_nu+1).

The displayed strict test on the card is precisely this upper bound
being <R, so it is sufficient. Conversely take a paying head p and its
exact nu=v3(p+1). Then 2^(nu+1)<=rho(p)<R. Its carry is eligible in
that layer, so A_nu is at least its carry and p_nu<=p. The upper
bound for p_nu is at most rho(p), proving necessity. The maximum's
valuation may exceed nu; permitting that gain is essential.

## Numerical value alone is insufficient

At z=35,r=8,k=2 the only integral odd heads are

| Word | Carry | Head | Canonical rank |
| --- | ---: | ---: | ---: |
| OOEEEEEE | 5 | 995 | 664 |
| OEEEEEEO | 131 | 981 | 982 |

The complete seven-word enumeration verifies the list. With R=800 only
the larger head pays. A single least-value representative is therefore
not an exact replacement for the valuation layers. This is a finite
compiler example, not a claim about an original source of rank 800.

## Persistence does not select a successful row

If a candidate reaches z with (r,k,A), append the actual next forward
letter. E gives the endpoint z/2 with r+1,k and the same A.
For O the new endpoint is (3z+1)/2 and the carry is
3A+2^r, with r+1,k+1. In both cases substituting the new endpoint
returns exactly the same original head. Extending a word preserves
candidates and their ranks; it supplies no strict improvement.

The modulus grows with k. The recurrence asserts neither a finite-state
quotient nor an orbit theorem forcing entry into its strict inequality.
The local append recurrence has analogues for the control maps. Their
cycles remain consistent with its finite decision property.
