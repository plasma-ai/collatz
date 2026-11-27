---
name: research/g0_cycles/higher_support_literal_descent/binary_returns/spacing
desc: "Exact split-carry and future/past spacing identities use ordinary integrality but do not yet supply a collective exclusion bound."
tags: []
sources: []
created: 2026-10-29T16:25:13Z
updated: 2026-10-29T16:25:13Z
---

# research/g0_cycles/higher_support_literal_descent/binary_returns/spacing

***

Let a unit-forcing cycle be split into words u,v, with u running from
phase x_i to x_j. Write D(w)=2^A(w)-3^K(w). The actual equations give

    N(u)=2^A(u) x_j-3^K(u) x_i,
    N(v)=2^A(v) x_i-3^K(v) x_j.

Multiplying and subtracting proves the exact identity

    N(u)D(v)-N(v)D(u)=D(uv)(x_j-x_i).

For forcing b, the left side is multiplied by b. No ordinary admission
is needed for this algebraic identity.

Ordinary admission does strengthen it to an integer spacing statement.
Suppose two distinct phases in one primitive ordinary cycle have the
same future exponent block, with S total halvings, and the same past
exponent block of length ell. The future equation and odd endpoint fix
their starting values modulo 2^(S+1): its numerator must equal 2^S
modulo 2^(S+1), and its odd coefficient is invertible. The past equation
fixes the current values modulo 3^ell, since powers of two are invertible
there. The Chinese remainder theorem gives

    x_i = x_j modulo 2^(S+1) 3^ell.

Their difference is a nonzero integer, so its absolute value is at least
that modulus. This last step uses actual integer phases; it is not a
statement about arbitrary unit-forcing rational words. The same reasoning
has a fixed-native-forcing version, with that forcing in the residues.

The open input is a collective estimate forcing a violation for every
hypothetical nontrivial ordinary cycle. The identities alone provide no
such bound, no target word and no rank descent. In particular a small
rational census that fails ordinary spacing does not supply a uniform
ordinary exclusion theorem. This is a possible additional ingredient for
the ordinary selector, not a solved alternative to it.
