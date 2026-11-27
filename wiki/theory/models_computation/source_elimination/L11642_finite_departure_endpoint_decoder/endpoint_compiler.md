---
name: theory/models_computation/source_elimination/L11642_finite_departure_endpoint_decoder/endpoint_compiler
title: "Ordinary endpoint compilation and the full carry test"
desc: "Distinct transient ancestors bound all pre-reserve endpoints; exact signed price and full residue tests decide each finite carry tree."
tags: []
sources: []
created: 2026-10-29T03:55:00Z
updated: 2026-10-29T03:55:00Z
---

# Ordinary endpoint compilation and the full carry test

***

For U(a)=a/2 on even a and (3a-1)/2 on odd a, fix a transient endpoint
a0=14 or20 and its proved ancestor minimum m=9 or20. Along any native
inverse prefix with p O letters and q E letters ending at a, put z=a0-1.
Every forward even ancestor 2b has b>=m, and these b values are distinct.
The exact shifted multiplicative identity gives

    a-1 = z*(2/3)^p*2^q * product_even_b (2b-1)/(2b-2).

The last factor decreases with b. Among all q distinct integers b>=m,
its product is largest on m,m+1,...,m+q-1. Thus, with the empty product 1,

    K(m,q) = product_{b=m}^{m+q-1} (2b-1)/(2b-2),
    a-1 <= z*2^(p+q)/3^p*K(m,q).                      (E1)

This is an upper bound for the actual ordinary endpoint, not merely a
lower bound for q. It is independent of a cutoff chosen for a low-state
potential. One elementary estimate explains its size:

    K(m,q)^2 <= (2m+2q-3)/(2m-3).                     (E2)

For each r=b-1>=1, (1+1/(2r))^2 <=(r+1/2)/(r-1/2), and the latter
products telescope. The inequality is strict when q>0. No asymptotic
estimate or logarithmic approximation enters the executable bound.

Apply this to a first-departure root H=2^(N+delta)*3^f-z from the first-departure proof:

    exit20: z=19, f even>=2, delta=4-3f/2;
    exit14: z=13, f odd>=1, delta=(7-3f)/2.

Fix the whole residual O cap f+e. The earlier exact half-margin proof
gives the coarse total E cap floor(f/2+3e/5). Let Q be the largest integer
no larger than that cap for which the original-price leading coefficient
still permits payment after all f+e O letters. In exact integers, putting
h=max(0,-delta) and c=2^(delta+h)*3^f, this is

    3^(f+e)*2^(36+h) >= D*2^(f+e+Q)*c.                (E3)

Equality remains in the candidate set. The signed constant is never
dropped when an actual endpoint is priced. The strict N-minus-h
domination bound justifies excluding a negative leading coefficient
uniformly over the finite full word bounds.

A paying word must reach its f-th O. At that instant it has an ordinary
negative-shadow endpoint a, with q<=Q. By E1,

    m <= a <= 1+floor(z*2^(f+Q)*K(m,Q)/3^f).          (E4)

The endpoint a is odd because the last inverse letter was O. For each
odd integer in E4, run the deterministic ordinary U path. Retain it only
if its first visit to a0 uses exactly f O letters and at most Q E letters.
Stop a test after a repeated state or after either count cap is exceeded.
Such a test always terminates within the finite count bound; no global
3x-1 convergence premise is used. Since a0 is transient, a successful
path is unique. Reverse its word to obtain the native pre-reserve word.
Conversely every native pre-reserve word ending at its f-th O occurs in
this list, by E4 and determinism.

If the retained path has q E letters, its FULL boundary rank is exactly

    H_boundary=2^(N+delta+f+q)-(a-1).                 (E5)

It has already consumed all A initial O letters from y, accounting for
the critical-cycle prefix. Its remaining carry may use at most e O and
Q-q E letters. Those letters are now tested on E5 with the entire actual
3-adic unit. The ordinary U rule and E1 are not imposed after this point.
Every partial O run is retained, and every endpoint is priced against R.
The source head clock is N+36; the donor clock is the critical/departure
prefix length plus f+q and the carry length. Nothing is reset.

The complete fixed-excess construction therefore has three finite parts:
the proved first-departure root list; the ordinary integer endpoints E4;
and their full native carry trees. The root with no departure has f=0,
H=2^(N+2)-4 and is handled directly. This replaces an exponential search
through pre-reserve words with deterministic ordinary paths from a finite
set of small integers. It remains a bounded decoder rather than a supplier.

## Exact full price and finite precision

For a root put h=max(0,-delta), c=2^(delta+h)*3^f, so
H=2^(N-h)*c-z. A residual word has u=2^ell, d=3^p and
nonnegative b, with full endpoint Q=(uH-b)/d. Direct subtraction gives

    d*D*(R-Q)=2^(N-h)*L+K,
    L=d*2^(36+h)-D*u*c,
    K=d*(D-C0)+D*(z*u+b).

For p<=pmax and ell<=Lmax, use

    b <= (2^Lmax-1)*3^pmax,
    |K| <= 3^pmax*|D-C0|
           +D*(z*2^Lmax+(2^Lmax-1)*3^pmax).

The program checks that N-h strictly exceeds the bit length of this
integer bound BEFORE any root or endpoint is pruned, including empty
endpoint panels. Thus L>0, or L=0 and K>0, is exactly the price test;
L<0 cannot be rescued by the signed constant. A separate bound of the
same form proves all full ranks positive. These finite guards are checked
for the fixed original and are hypotheses of this optional coefficient
pruning, not consequences of the generic small-N theorem.

For a compiled boundary replace delta by delta+f+q and z by a-1.
A residue modulo 3^(e+1-p) then carries every needed divisibility test,
including the final 3-free condition. E sends v to 2v-1 at that precision;
O is available exactly when v is divisible by 3 and sends it to 2v/3,
reducing precision by one power. E is retained even when O is legal.
A state congruent to 1 modulo 3 has only E forever and cannot supply a
later even canonical rank. With all odd letters spent, a final E likewise
cannot create a canonical rank. These are the only such terminal prunings;
leading-price pruning retains equality and uses the proved guard above.
Every other finite carry branch is visited. A computational cap is an
incomplete run and never yields an exclusion.

## First tests and fixed-source decisions

the endpoint module checks E1 and E2 on 1,555 native prefixes, without
asserting them merely from those tests. On the unchanged fixed original,
excess12 has only six eligible endpoints across all119 roots. Their maximum
E4 bound is82; 507 odd endpoint tests and78 full carry states reproduce the
complete no-payer result. The separate dynamic prefix method reaches the
same result in451 states; its ancestor table is not used by this compiler.

The new construction was then actually used beyond the smaller decision:
excess24 covers all285 roots,125195 odd endpoint tests,481 eligible
endpoints and3574 full carry states, with no payer. Its maximum E4 bound
is13428. This is a bounded-input exclusion, not evidence of a divergent
source or an unbounded absence of donors.

Excess32 also finishes: all395 roots,4372898 odd endpoint tests,9280
eligible endpoints and67224 full carry states, with no payer. The maximum
E4 bound is486455. It does not supply a cut-and-carry selection rule.

The j25 calibration still returns the actual partial-O payer at excess27,
with O27,E13 and both original head clocks. It is a calibration only;
the fixed negative cases never substitute that different source.

The exact next gap is a paying carry on one of these source-conditioned
boundary states together with a valid choice of actual source cut. Neither
the finite endpoint list nor its smaller running time bounds the required
excess, forces a payer at a fixed cut, or closes the complete supplier.

The U cycle endpoints are excluded from the transient hypothesis, so the
5-cycle and17-cycle controls are not contradicted. The +5 affine constants
are different. An ordinary positive shadow, distinct integer states, a
fixed actual ternary unit and original rank are essential; a rational or
2-adic path cannot replace them. All results here are author-recorded.
