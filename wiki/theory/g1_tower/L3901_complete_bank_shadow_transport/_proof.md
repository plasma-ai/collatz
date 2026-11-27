---
name: theory/g1_tower/L3901_complete_bank_shadow_transport/_proof
desc: Retaining the power of two closes variable-clock transport, while exact binary precision and the good-reset numerator fix its validity boundary and denominator.
tags: []
sources: []
created: 2026-10-27T16:10:00Z
updated: 2026-10-27T17:50:30Z
---

# theory/g1_tower/L3901_complete_bank_shadow_transport/_proof

***

Parity is well defined on Z[1/3], since its denominators are odd.
Substituting the bank equation into the actual companion gives

```text
X-z=2^(a+K) 3^(-r-D)m'.
```

This difference has binary valuation exactly H=a+K because m' is odd.
Whenever two such rational inputs have the same parity, their difference
is multiplied by three on an odd step and divided by two on every step.
Induction therefore gives matching parities for the first H steps: before
step j<H the difference still has positive binary valuation. After any
h<=H steps, with q odd steps, the difference is
2^(a+K-h)*3^(q-r-D)m'. This proves the displayed transport and retains
the entire offset T^h(z). The resulting expression is the actual integer
T^h(X), rather than an independently chosen rational candidate. The
nonnegative new exponent a'=a+K-h permits the same argument at the next
bank. At h=H the difference has binary valuation zero, so the next
parities differ. The claimed precision boundary is exact.

For the conductor clause put b=3^r c, an integer. The entry shadow is

```text
z=(3^D b-2^a A)/3^(r+D).
```

The first term of its numerator has ternary valuation at least D, while
2^a A has valuation nu<D. Thus the numerator's valuation is exactly nu and
the reduced denominator is 3^(r+D-nu), with positive exponent.

At a reduced rational b/3^h with h>0, an even step divides the even
numerator by two and leaves its ternary unit status unchanged. An odd
step is

```text
T(b/3^h)=(b+3^(h-1))/(2*3^(h-1)).
```

When h>1 its new numerator is still a ternary unit; when h=1 it is an
integer. Hence each odd step removes exactly one denominator factor until
the denominator clears. Subsequent steps stay integral. After q odd
steps the reduced denominator is exactly 3^max(r+D-nu-q,0).

The companion need not be the original source, and its clock need not
coincide with the original clock. Its original price must be supplied
when it is selected. Neither a zero conductor nor a large value of
D-nu states that the companion equals the original endpoint. Replacing
the shifted coordinate or multiplier in a control map requires its own
bank and parity equations; the present identity excludes no signed or
quinary cycle.
