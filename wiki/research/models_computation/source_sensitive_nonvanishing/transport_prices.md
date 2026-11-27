---
name: research/models_computation/source_sensitive_nonvanishing/transport_prices
title: "Full-price fixed-form transport"
desc: "Exact primitive content leaves a positive per-root local-product floor; later sublinear windows pay both endpoints and cannot supply a decaying product."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:23:06Z
---

# Full-price fixed-form transport

***

[[theory/models_computation/L10918_native_aggregate_transport_price/_index|L10918 proves the transport prices]].

The sourcewise target is stated in [sourcewise height](sourcewise_height.md).
The following exact price bounds are proved at author standing. They concern
the three-term aggregation specified here, not all correlated encodings.


One possible repair is to transport all prefix identities to the same
three fixed forms X,Y,X-Y. This replaces the growing list of deposits by
one integer E. Test the actual local product after charging its entire
nonunit part; do not pretend that this aggregated deposit is an S-unit.
This uses the direct t-coordinate identity. Its three-term nonunit
product includes E_* and is NOT the two-endpoint price P of CSU-root;
a bound with this extra price cannot be inserted into the old consumer.

Write p=243, q=128, R=115, and let one fixed positive native source s
supply all t_j and d_j in {8,9}. For a prefix of length B>=1,

    p^B s = q^B t_B + E_B,
    E_B = sum_(k=0)^(B-1) d_k p^(B-1-k) q^k > 0.

For a positive integer x write x_* for its prime-to-6 part. Set
e=v2(d_0), f=v3(d_(B-1)), so e is 0 or 3 and f is 0 or 2.
The first and last terms in E give exactly v2(E)=e and v3(E)=f:
every later term has 2-valuation at least 7, and every earlier term
has 3-valuation at least 5. The native endpoint equations also give
v2(s)=e and v3(t_B)=f. Consequently the FULL primitive content is

    g = gcd(p^B s,q^B t_B) = 2^e 3^f g_*,
    g_* = gcd(s_*,(t_B)_*).

Let A=p^B s/g, D=q^B t_B/g, F=E_B/g. Then A=D+F, gcd(A,D)=1,
and A is the largest term. No zero subsum or endpoint was removed.
For these three fixed forms the selected local value product is

    Pi = A_* D_* F_* / A
       = (s_*/s) ((t_B)_*/g_*^2) E_B/p^B.            (AG)

Indeed, at infinity select D,F; at 2 and 3 omit a form with unit
local value. Each pair has determinant of absolute value one. The
remaining smooth parts cancel exactly, leaving the displayed product.
This computation is elementary and uses no Subspace Theorem premise.

Since (t_B)_*>=g_* and g_*<=s_*, while E_B>=8p^(B-1),

    Pi >= 8/(p s).                                  (AG-root)

This is uniform in B for the SAME s. Also g<=72s_*, so A grows
without bound if that source had an infinite native history. Thus this
encoding cannot obtain Pi tending to zero, much less Pi<=A^(-delta)
for fixed delta>0, along that history. The obstruction comes from the
full nonunit deposit price, not a theorem's dimension cutoff. A finite
Pi<1 is possible: s=19, B=1 gives t_1=36, E=9, g=9, A=513 and
Pi=19/513=1/27. It would be false to claim every local product is >=1.

Standing: the exact identities and lower bound are proved here. This
is a failure of this proposed way of obtaining a decaying product;
it is not a counterexample to CSU-root and asserts no infinite native
source exists. Importing a new source-conditioned height theorem could
still end the hypothetical history; aggregation alone does not supply it.

## Subtraction and later windows

Subtracting adjacent transported prefix identities removes E_B but
returns q t_(B+1)=p t_B-d_B. The endpoints are now both later integers.
More generally, between positions i and i+h put u=t_i, v=t_(i+h),

    p^h u = q^h v + E_(i,h),
    E_(i,h) = sum_(k=0)^(h-1) d_(i+k) p^(h-1-k) q^k.

The same exact content and formula (AG) hold with s,B,t_B replaced
by u,h,v. This statement retains the actual common original s, not
independently chosen representatives for different windows.

Suppose i>=1 and the native history continues beyond i+h. Incoming
and outgoing guards then give u<=72u_* and v<=72v_*. The full content
has g_*=gcd(u_*,v_*) dividing E_(i,h), and

    8(p^h-q^h)/R <= E_(i,h) <= 9(p^h-q^h)/R < 9p^h/R.

The exact product therefore satisfies

    Pi_(i,h) = (u_*/u)(v_*/g_*^2) E_(i,h)/p^h
             >= v/(72^2 p^h E_(i,h))
             > R v/(9*72^2 p^(2h)).                 (AG-window)

The first inequality uses g_*<=E_(i,h). All denominators and the full
primitive gcd have already been charged. From the original recursion,

    t_j >= (s-9/R)(p/q)^j + 9/R
        > (106/115)s (p/q)^j.

Writing ell=log2(p/q), this yields

    log2 Pi_(i,h) > log2(106s/(9*72^2)) + ell*i - (log2 p+log2 q)*h.  (AG-price)

Thus bounded windows and even h=o(i) have Pi tending to INFINITY on
a hypothetical infinite source. More precisely, if
limsup h/i < ell/(log2 p+log2 q), this particular fixed-form encoding
cannot produce a decaying product. The exact threshold is about 0.062;
the formula, not its decimal, is the assertion. This treats a second
repair, including growing sublinear windows, rather than stopping at
the full-prefix obstruction.

Longer windows are not ruled out. Formula (AG) isolates the price they
must overcome: for interior windows Pi is comparable, by absolute
constants, to v/g_*^2, since u/u_*<=72, v/v_*<=72 and
8/p<=E_(i,h)/p^h<9/R. In particular Pi<1 requires
g_*^2>8v/(p*72^2). No assertion that one ordinary source supplies
such large endpoint gcds is proved. Nor is a bounded-dimensional
combination of MANY correlated windows reduced to this three-term
calculation. The result does not prohibit a construction retaining the
expanded unit terms and exploiting their correlations.

Standing: AG-window and AG-price are proved here; the positive-gain
supplier for long windows or for a correlated system remains open.
No generic impossibility theorem for fixed-dimensional encodings is claimed.


Run the evidence entry point with `--part transport_prices`. It checks all
8,190 short words, the direct and L4292 histories, and a deterministic
256-letter Thue history: 90,458 prefixes and 378,614 interior windows.
Complete inverse roots, native guards, exact content and full nonunit parts
are checked. Short words and physical fixtures use every interior window;
the Thue history uses bounded and proportional samples. The minimum finite
prefix product is 1/27, at the displayed s=19 witness. These are changing
finite roots, never an infinite ordinary source.

No control cycle is excluded. The growth bound uses p>q, deposits 8 or 9,
and s>=1 in this specific ternary GE normalization. Complete native cyclic
returns do not obey this expanding identity throughout their cycle.
Quinary GE uses 3125/128, its own offsets and guards, and primes 2 and 5;
none of these constants or valuation bounds is transplanted to it. The
complete cycles remain in the [evidence index](evidence/_index.md).

The surviving missing input is a native height bound across growing
correlated systems, or integrality-forced repetition for one source.
No recognized published open problem is known to follow from these price
obstructions alone, and no impossibility theorem for every height method
is asserted. The broader consumers remain in [applications](applications.md).
