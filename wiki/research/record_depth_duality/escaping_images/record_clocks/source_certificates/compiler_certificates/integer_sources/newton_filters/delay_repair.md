---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/delay_repair
desc: "A symbolic first-difference filter repairs the quadratic positive-cone delay, and its concatenated no-00 formal code has unbounded fully paid original-source bills."
tags: []
sources: []
created: 2026-10-29T14:12:56Z
updated: 2026-10-29T14:12:56Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/delay_repair

***

This author argument applies the mixed-price framework to the exact
delay family of [[theory/models_computation/L11861_quadratic_positive_filter_delay/_index|L11861]].
It proves a certificate on that obstruction, not coverage of all avoiding
tapes or strict extension of infinite coverage classes.

For odd a>=3 put b=a+2, t=(a-1)/2, D=tb and w=a+b-1=2a+1.
Start with 101...101 of length a and define

    e_(n+a)=e_n+1_(n=ell*b-1 for some 1<=ell<=t),
    p(x)=(1+...+x^(a-1))(1+...+x^(b-1)).

The pulse residues are the initially zero classes 1,3,...,a-2 mod a,
each used exactly once. The tape is binary, has no 00 and is all ones
from position D. Its length-a counts satisfy

    S_n=(a+1)/2+min(t,floor(n/b)).

Thus (p*e)_n=sum_(j<b)S_(n+j) and
Delta(p*e)_n=S_(n+b)-S_n=1 for 0<=n<D. The filter
c=(x-1)p has constant forcing one for D starts, with m=D-1,
degree w, and complete word length D+w. The primitive threshold
K_0>T_1=1 holds: the initial 101 excludes K_0=1, whose positive
source would be seven and whose next three digits are 100.

The pure-order consequence of
[[theory/models_computation/L11868_mixed_native_difference_price/_index|L11868]]
gives the convenient conservative bound

    g>=8^(D+1)/p(r)-9,       r=9/8.

There is also direct positivity: (x-1)p applied to g is sum_j p_j K_j,
so its state plus forcing is strictly positive on every positive source.

For a>=5, w<=m and w<D. Pad the coefficients of p to m row weights.
For every ordinary positive-cone column available at this same endpoint,
j=0,...,w, its product with the row is

    sum_i p_i(e_(i+j+1)-e_(i+j))=1.

This strict separator excludes every nonzero nonnegative filter with
the same constancy length and endpoint. The signed order-one repair
works there. Changing length was already another valid repair; no
infinite coverage comparison is inferred.

## One infinite formal code with paid shifts

Let a_n=2^(n+2)+1, and let W_n be the prefix just constructed of
length L_n=D_n+2a_n+1. Concatenate W_0 W_1 ... and put
u_n=sum_(j<n)L_j. Every block starts and ends with one, so this single
formal code avoids 00. Each certificate is shifted to its actual start
u_n and charges the same hypothetical original g_0.

Inductively u_n<D_n. The initial inequality is immediate. Since
a_(n+1)=2a_n-1,

    u_(n+1)<2D_n+2a_n+1<D_(n+1),

the last difference being a_n(a_n-4)>0. Also

    p_n(r)=64(r^(a_n)-1)(r^(a_n+2)-1)<64r^(2a_n+2).

The original-source bound therefore exceeds

    8^(D_n-1)r^(-u_n-2a_n-2)-8r^(-u_n)-1,

which tends to infinity, because D_n is quadratic in a_n and u_n<D_n.
The formal code cannot be the tape of any positive integer native
source. This conclusion follows from the explicit construction and
its cost bound, not from convergence of changing finite realizers.

The evidence realizes its first five blocks on one 9529-bit positive
source, keeping all 3177 native steps, all entrances and all endpoints.
The parameters (a,u,D) are

    (5,0,14), (9,25,44), (17,88,152),
    (33,275,560), (65,902,2144).

The seven individual symbolic tests include a=3,5,9,17,33,65,71.
Their integer sources and prices are regenerated from the stated words.
No claim is made that previous methods fail on this constructed code.
Arithmetic coverage of every actual infinite tape remains the missing
link in [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/newton_filters/coverage|the occurrence-or-charge problem]].
