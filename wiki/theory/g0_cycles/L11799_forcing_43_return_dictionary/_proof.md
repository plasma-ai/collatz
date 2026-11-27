---
name: theory/g0_cycles/L11799_forcing_43_return_dictionary/_proof
desc: "Exact forcing-43 dictionary for the missing-43 return class."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11799_forcing_43_return_dictionary/_proof

***

## Conjugacy and converse

The numerator of the word \(1^{a+3},5\) is
\(3^{a+4}-2^{a+4}\), and its exponent sum is \(a+8\).
Substitution in both affine coefficients gives
\[
H P_a=Q_a H,\qquad H(X)=(40X-3)/43.
\]
Multiplying all target values by43 replaces its forcing one by43. Thus
\(w_i=40X_i-3\) transports the whole closed canonical word with that
forcing. Odd integer X_i is equivalent to integer \(w_i\equiv37\pmod{80}\),
and positive odd X_i gives positive w_i. The converse follows from
\(X_i=(w_i+3)/40\); positive w_i with that residue gives positive odd X_i.

The source and target words close exactly. For any positive-exponent word
with odd forcing, once a rational value has a nontrivial dyadic denominator,
the next step retains an odd numerator and strictly increases its dyadic
denominator exponent. An initially integral closed orbit therefore has
integral intermediate values. Each is odd, since an even value followed
by an odd-forcing step would acquire a denominator. This proves exactness
of the prescribed valuations, rather than merely a formal affine return.
The same argument applies to the reconstructed two-lap physical word
when the number of returns is odd: its alternating blocks are
\(1^a(3,1,2,1)\) and \(1^a(1,2,1,5)\), with canonical partners X and2X+1.

Modulo43 each forcing-43 step multiplies by a unit. Hence the property
43 not dividing a value propagates around the whole target word. This is
the missing branch of the rational H-fold. The dictionary does not imply
that physical values are distinct or exceed five; these are separate
restrictions when the statement is used on a hypothetical least cycle.

## Ordinary residues

The preceding return gives, modulo81,
\(2^{a+8}X_i\equiv2^{a+1}\), whence
\(128X_i\equiv1\pmod{81}\) and \(X_i\equiv50\pmod{81}\).
An odd positive such integer is at least131. At a block start,
\(w_i=40X_i-3\equiv2\pmod{15}\). Both allowed exponents1 and5
preserve this class under \((3w+43)/2^e\); it therefore holds at every
phase, not only at a sampled set of block starts.

Consequently, if integers a_t sum to M with M dividing15, then
\(M\mid\sum_t a_t w_t\). This supplies direct admission for those
weighted means. A gcd test against a target determinant is only another
sufficient admission condition, not a necessary one.

For a closed two-arc target with slopes u,v, reduction modulo43 gives
uv=1. All h-word phase slopes are squares modulo43, whereas -1 is not.
Writing q=rv+(1-r)u, one has
\[
(v-u)(r+(1-r)u)=(1-u)(q+1)\pmod{43}.
\]
When the coefficients are defined modulo43 and v-u is nonzero there,
coupling to zero is exactly q=-1. If v=u, then u=v=1 and coupling is
impossible. Since2=3^27 modulo43 and3 has order42, target counts(l,s)
for q=3^l/2^s must satisfy l-27s=21 modulo42. This restricts a finite
count search; it does not supply a literal target.

**Verification record.** The displayed coefficient and modular arguments
are complete at author standing, tier0. Native forcing controls are part
of the shared replay. No complete classification of 3x+43 cycles is assumed.
