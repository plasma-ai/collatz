---
name: theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_proof
title: 'Proof: the single-seam shell at every magnitude'
desc: Proof dossier for L587, the single-seam shell at every magnitude (candidate proof awaiting adversarial audit) -- consumes L372's (4)/(S)/(V)/theta facts and L328 at their ledger strength, takes no L576 input, and assigns itself no tier.
tags: []
sources: []
created: 2026-07-29T19:48:53Z
updated: 2026-07-29T19:48:53Z
---

# Proof: the single-seam shell at every magnitude

***

**Candidate proof awaiting adversarial audit.** Imported claims are L372,
author-recorded (tier 0), and L328, tier 1, both read live. No L576 input.
This proof assigns itself no tier.

Notation as in `_index.md`: `(p, q) = (p_j, q_j)`, `(p', q') = (p_{j-1},
q_{j-1})`, `D = 2^p - 3^q`, `D' = 2^{p'} - 3^{q'}`, `M = |D|`,
`alpha = log_2 3`, `Q = log_3 q_{j+1}`, `B_0 = 3^q / q_{j+1}`, and
`theta_j = p_j - q_j alpha`.

## 1. Imports, at their ledger strength

From L372 (tier 0, author-recorded), consumed verbatim and never re-proved:

- **(4)** `rho_j D' - rho_{j-1} D = (-1)^j 2^{p + p' - 2}`, hence
  `gcd(D', D) = 1` and `rho_j D' == (-1)^j 2^{p+p'-2} (mod D)`.
- **(S)** `0.3 * 3^{q_j} / q_{j+1} < |D_j| < 0.8 * 3^{q_j} / q_{j+1}`, at every
  convergent level.
- **(V)** the balanced-path corollary `m alpha - 2.1 <= v_m <= m alpha + 1.1`
  for `1 <= m <= q_j - 1`, stated for the two unit-defect heights
  `v_m in {E_m, E_m - 1}`. Taking **both** sign instances gives the prefix-height
  form used below:

  > **(V*)** `s alpha - 1.1 <= E_s <= s alpha + 1.1` for `1 <= s <= q_j - 1`;
  > and at `s = q_j`, `E_{q_j} = p_j` with `|theta_j| < 1/12`, so (V*) holds
  > there too.
- **Cond+(j)** `q_j - q_{j-1} >= 3.2 Q + 12`, established in L372 section 5 for
  `j = 5` and `7 <= j <= 13` numerically, and for every `j >= 14` from L328's
  effective irrationality measure (three applications, constants audited there).

`D` is odd and prime to 3 (if `3 | 2^p - 3^q` then `3 | 2^p`), so `2` and `3`
are units mod `D`; `Z[1/2]` divisibility by `D` is therefore well defined.

## 2. The single-seam perturbation law

**Lemma 1.** Let `w = (e_0, ..., e_{q-1})` have prefix heights `E_i` and
`rho(w) = SUM_{i<q} 3^{q-1-i} 2^{E_i}`. Fix `1 <= s <= q` and an integer `delta`
with `|delta| = mu >= 1`, and let `w'` be `w` with
`(e_{s-1}, e_s) -> (e_{s-1} + delta, e_s - delta)` (subscripts cyclic; `s = q`
meaning `(e_{q-1}, e_0)`). For the interior seams `1 <= s <= q - 1` the
following is an identity in `Z[1/2]`; at the wrap seam `s = q` it is not an
identity of values (there the move changes `q - 1` summands of `rho`), but the
displayed quantity, with `3^{-1}` read as the inverse of the unit 3 mod the odd
`D` prime to 3, differs from `rho(w') - rho(w)` by a unit factor mod `D`, so it
decides `D | rho(w')` exactly the same:

```
rho(w') - rho(w) = 3^{q-1-s} 2^{E_s} (2^{delta} - 1)
                 = eps (2^mu - 1) 2^{V} 3^{q-1-s},
     eps = sign(delta),    V = E_s - mu [delta < 0].
```

*Proof.* Interior seams first. Adding `delta` to `e_{s-1}` raises `E_i` by
`delta` for all `i >= s`; subtracting `delta` from `e_s` lowers `E_i` by `delta`
for all `i >= s + 1`. The two cancel from `i = s + 1` on, so
`E_s -> E_s + delta` and no other prefix height moves. Only the `i = s` summand
changes, by `3^{q-1-s} 2^{E_s}(2^{delta} - 1)`. For `delta = +mu` this is
`(2^mu - 1) 2^{E_s} 3^{q-1-s}`; for `delta = -mu`,
`2^{-mu} - 1 = -(2^mu - 1)/2^mu`, giving `-(2^mu - 1) 2^{E_s - mu} 3^{q-1-s}`.
Since letters are `>= 1`, `E_s >= s >= 1`, so `V >= E_s - mu >= 1 - mu`: the
exponent can be negative only for `delta < 0` at small `s`, and `2^{mu}` clears
every denominator that can occur. This is the only source of a denominator, and
it is always a power of 2, so multiplying by the unit `2^{mu}` puts everything
back in `Z` without changing divisibility by the odd `D`.

Wrap seam `s = q` (`E_q = E(w)`, the letter sum). Here `e_0` moves, so every
summand `1 <= i <= q - 1` changes and the direct computation gives
`2^{delta} rho(w') = rho(w) + (2^{delta} - 1) 3^{q-1}`. Write `F` for the
displayed quantity at `s = q`, i.e.
`F = rho(w) + eps (2^mu - 1) 2^{V} 3^{-1}` with `V = E_q - mu[delta<0]`. For
any `w` with `2^{E(w)} == 3^{q} (mod D)` — in particular `w = s_j`, where
`E = p_j` and `2^{p_j} == 3^{q_j} (mod D_j)`, the only word Lemma 2 applies
this to — substituting `2^{E_q} == 3^q` into `F` and comparing with the
identity above gives, for either sign of `delta`,

```
F == 2^{delta} rho(w')   (mod D).
```

Since `2^{delta}` and `3` are units mod the odd `D` prime to 3, `F` decides
`D | rho(w')` exactly, which is the only use every later lemma makes of it
(Lemma 4 clears the negative 3-exponent by the unit `3`). Machine cross-check:
the evidence decides every wrap-seam configuration both by this collapse and by
direct divisibility of the rebuilt word, with zero mismatches. QED

Note `mu = 2` is the unique magnitude with `2^mu - 1` a power of 3; that is why
the `mu = 2` case reads as a shift of the 3-exponent from `q-1-s` to `q-s`
rather than as a conductor multiple.

## 3. The two-monomial collapse

**Lemma 2.** With the notation of Lemma 1 applied to `w = s_j`,

```
D | rho(w')   <=>   D | C,
C := (-1)^j 2^{p+p'-2} + eps (2^mu - 1) D' 2^{V} 3^{q-1-s} .
```

*Proof.* `D' rho(w') = D' rho_j + eps (2^mu - 1) D' 2^V 3^{q-1-s}`; substitute
`D' rho_j == (-1)^j 2^{p+p'-2} (mod D)` from (4). Since `gcd(D, D') = 1`,
multiplication by `D'` is invertible mod `D`. QED

**Lemma 3 (rotation is free).** For every `i`, `2^{E_i} rho(r_i w) = 3^i rho(w)
+ c_i D(w)` with `c_i = SUM_{m<i} 3^{i-1-m} 2^{E_m}`, a formal identity in the
letters valid in `Z[1/2]`. Since `2` is a unit mod the odd `D`, `D | rho` is a
property of the necklace class, so the whole rotation orbit of `w'` is decided
by Lemma 2 and the "cut" disappears from the problem. (This is L372's rotation
transport; it is restated because the moved words here may have one negative
prefix height.)

## 4. Two normalizations and the certificate

Write `C` as two signed monomials. Put `2^mu - 1 = 3^{c} N'` with
`c = v_3(2^mu - 1)` and `3` not dividing `N'`, so

```
term 0:  sign (-1)^j,               coeff 1,          (A_0, G_0) = (p+p'-2, 0)
term 1:  sign eps * sgn(D'),        coeff N' |D'|,    (A_1, G_1) = (V, q-1-s+c)
```

Both coefficients are odd and prime to 3.

**Lemma 4 (normalization).** For `t in {0, 1}` replace `(A_1, G_1)` by
`(A_1 + t p, G_1 - t q)` and then divide both terms by `2^{lambda} 3^{nu}`,
`lambda = min A`, `nu = min G` (coordinatewise minima), giving an integer `C_t`.
Then `D | C <=> D | C_t`.

*Proof.* `2^{p} == 3^{q} (mod D)`, so multiplying term 1 by
`2^{tp} 3^{-tq} = (2^p/3^q)^t` fixes its residue; and `2^{-lambda} 3^{-nu}` is a
unit mod `D` because `gcd(6, D) = 1`. Exponents after subtraction of the minima
are `>= 0` by construction, so `C_t` is an integer. QED

**Lemma 5 (the certificate).** If both normalized terms have absolute value
`< M/2`, and either exactly one has 2-exponent 0 (**W2**) or exactly one has
3-exponent 0 (**W3**), then `0 < |C_t| < M`, so `D` does not divide `C_t`, `C`,
or `rho(w')`.

*Proof.* Size gives `|C_t| < M`. W2: the term with 2-exponent 0 is odd (odd
coefficient), the other is even, so `C_t` is odd, hence nonzero. W3: modulo 3 one
term vanishes and the other does not (its coefficient and its power of 2 are
prime to 3), so `C_t` is nonzero. A nonzero integer of absolute value `< M = |D|`
is not a multiple of `D`. QED

No prime of a conductor, no factorization, and no bound on a quotient `C = tD`
is used anywhere. In particular **L372's Regime W -- its quotient argument
modulo `3^b` -- is not used**, at any magnitude, including `mu = 1`.

## 5. The two-interval cover

Throughout, by (S), `M/2 > 0.15 B_0 > B_0/9`, so it suffices to put each
normalized term below `B_0/9`. Write `K := log_3(2^mu - 1) <= mu log_3 2`; note
`c <= K`.

**T (`t = 0`).** Here `nu = 0` when `q-1-s+c >= 0`, which holds at every
interior seam (`s <= q-1`); at the wrap (`s = q`) with `c = v_3(2^mu - 1) = 0`
(every odd `mu`), the second 3-exponent is `-1` and normalization T takes
`nu = -1`: the terms become `3·2^{p+p'-2-V}` and `(2^mu - 1)|D'|` (up to
sign); the wrap block below closes that case. On interior seams
`lambda = V` since `V <= p < p+p'-2` for
`p' >= 3`. The terms are `X_0 = 2^{p+p'-2-V}` and
`X_1 = N'|D'| 3^{q-1-s+c}`. By (V*) and `|theta| < 1/12`,

```
log_3 X_0 = (p+p'-2-V)/alpha <= (q+q'-s) + (mu[delta<0] - 0.73)/alpha
                             <= (q+q'-s) + K + 0.18 ,
log_3 X_1 <= q' + (q-1-s) + K + log_3(0.8/q) < q+q'-s + K - 1 ,
```

using `V >= s alpha - 1.1 - mu[delta<0]` from (V*) and
`mu log_3 2 <= K + log_3 2` from `2^mu <= 2(2^mu - 1)`.

Both are `< B_0/9 = 3^{q - Q - 2}` as soon as

```
(T)   s >= q' + Q + K + 3 .
```

W2 fires: after dividing by `2^V`, term 1 has 2-exponent 0 and term 0 has
`p+p'-2-V >= p'-2 >= 1`.

**T at the wrap (`s = q`, `c = v_3(2^mu - 1) = 0`, `nu = -1`).** For
`c >= 1` (i.e. `mu` even) the wrap's second 3-exponent is `c - 1 >= 0`
and the `nu = 0` case above already covers it, so exactly the
odd-`mu` wrap remains. Write `a = log_3 2` and `g = q - q'`. The wrap
move sends
`E_q = p` to `p + delta`, so `V = p` at `delta = +mu` and `V = p - mu`
at `delta = -mu`, and after normalization (`lambda = V`, legitimate at
the wrap since `V <= p <= p+p'-2`) the two magnitudes are

    X_0 = 3·2^{p+p'-2-V} ,      X_1 = (2^mu - 1)|D'| .

With `theta' = p' - q' alpha`, `|theta'| < 1/12`, and `a alpha = 1`,

    (W0)   log_3 X_0 = 1 + a(p+p'-2-V)
                     = 1 + q' + a(theta' - 2 + mu[delta<0])
                     < q' + 1 + mu a ,

since `theta' < 2` and `mu >= 1`; and by (S) at level `j-1`,

    (W1)   X_1 < 2^mu · (4/5) 3^{q'}/q < 3^{q' + mu a} ,

stronger by one factor of 3. The magnitude budget `mu <= mu_max(j)` is
exactly

    (WM)   g >= 2Q + 2 mu a + 7 ,

so `g - (Q + mu a + 3) >= Q + mu a + 4 > 0`, i.e.
`q' + 1 + mu a < q - Q - 2`, and (W0)/(W1)/(WM) put both terms strictly
below `3^{q-Q-2} = B_0/9 < M/2`. Nonzero: `X_1 = (2^mu - 1)|D'|` is
odd·odd, 2-exponent 0, while `X_0`'s 2-exponent is
`p+p'-2-V >= p'-2 >= 1` (`p' >= 3` at every level in scope), so exactly
one term is odd and **W2** fires; Lemma 5 gives `0 < |C_T| < M`. No
finite scan, no rounded decimal, and no new magnitude hypothesis enters:
(WM) is the stated `mu_max(j)` verbatim.

**H (`t = 1`).** Now term 1's 3-exponent is `q-1-s+c-q = c-1-s < 0` for
`s >= c`, so `nu = c-1-s` and term 1 becomes the unique 3-minimal term: **W3**
fires. (Degenerate seams `s <= c - 1` — possible only when
`c = v_3(2^mu - 1) >= 2`, i.e. `6 | mu`, and there are at most `c - 1 <= K`
of them: there `nu = 0`; if `s <= c - 2` term 0 is the unique 3-minimal term
and W3 fires with the roles swapped, and if `s = c - 1` both 3-exponents
vanish but in the high subcase `lambda = p + p' - 2` leaves term 0 with
2-exponent 0 and term 1 with `V - p' + 2 >= 1`, so **W2** fires; the size
bounds below only improve at these tiny `s`. The evidence machine-checks the
fired witness at every such row.) Two subcases by which term attains
`lambda`.

- **H-low, `V + p <= p+p'-2`, i.e. `V <= p'-2`.** Then
  `X_0 = 2^{p'-2-V} 3^{s+1-c}`, `X_1 = N'|D'|`. By (V*),
  `log_3 X_0 = (p'-2-V)/alpha + (s+1-c)
  <= q' + 1 - c + (mu[delta<0] - 0.83)/alpha <= q' + K + 1.2` (the same
  `mu log_3 2 <= K + log_3 2` accounting as in T), and
  `log_3 X_1 <= q' + K + log_3(0.8/q) < q' + K`. Both below `B_0/9` when
  `q - q' >= Q + K + 4`.

- **H-high, `V >= p'-1`.** Then `lambda = p+p'-2`, so `X_0 = 3^{s+1-c}` and
  `X_1 = N'|D'| 2^{V-p'+2}`. By (V*),
  `log_3 X_0 <= s+1` and
  `log_3 X_1 <= q' + (s-q') + 2.01 + K + log_3(0.8/q) < s + K + 2`.
  Both below `B_0/9` when

  ```
  (H)   s <= q - Q - K - 4 .
  ```

**Coverage.** For a given `(s, delta)`: if `V <= p'-2` use H-low (no condition on
`s` beyond `q-q' >= Q+K+4`); otherwise `V >= p'-1` and (T) ∪ (H) covers every
`s in [1, q]` provided

```
(OV)   q - q' >= 2Q + 2K + 7 .
```

Since `K <= mu log_3 2 <= 0.631 mu`, (OV) holds whenever

```
mu <= mu_max(j) = (q_j - q_{j-1} - 2 Q - 7) / (2 log_3 2)
```

-- and the sharper accounting in `_index.md` (`(q-q'-2Q-10)/log_3 2`) is the
empirically observed boundary; the conservative bound above is what these
inequalities prove. Under `Cond+(j)` alone (`q-q' >= 3.2Q+12`), (OV) and the
H-low condition hold for every `mu` up to that bound, and for `mu = 1, 2` they
hold outright.

**Therefore:** at every level with `Cond+(j)` and every `mu <= mu_max(j)`, every
single-seam configuration is closed by Lemma 5 at `t = 0` or `t = 1`. With
Lemma 3 this is the whole rotation orbit, and with Lemma 2 the whole formal
family. QED (modulo the audit this proof has not had.)

## 6. Levels where Cond+ fails, and the `j = 3` exception

`Cond+(j)` fails exactly at `j in {3, 4, 6}` (L372 section 5). At `mu = 2` the
exhaustive exact scan closes `j = 4` (0 hits of 24 canonical, 264 redundant) and
`j = 6` (0 of 106, 5512 redundant). At `j = 3` the formal family has **one**
canonical hit (4 redundant presentations); it is letter-invalid, so the
letter-valid clause holds and the formal claim is sharp at its lower endpoint.
For `mu >= 3` those three levels are not claimed.

## 7. What this does and does not give

- `mu = 1` is L372 clause (i), reproved with Regime W deleted.
- `mu >= 2`: every moved word is letter-invalid, because `s_j` has letters in
  `{1, 2}`. The cycle corollary is therefore **vacuous for `mu >= 2`**. No
  candidate word, cell, or integer is removed.
- Nothing here reaches area >= 2 at **two or more distinct seams**: those
  collapses have three or more monomials and this two-monomial mechanism does not
  transport to them. The letter-valid content of the metric-area ladder above
  area 1 lives entirely in the multi-seam families.
- Nothing here touches L372 Theorem M's top-band fence, the `m = 92` corner, or
  L526.

## Evidence

`evidence/main.py`, exact integer arithmetic, standard library only. Exit 0 means
every printed assertion passed.
