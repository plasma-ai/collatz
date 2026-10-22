# SM algebra, jump lemmas and height boundaries

[cut]

## 1. Setting

Fix a source word `xi` in `{0,1}^N` and write `F(z) = T_xi(z) = sum_(j>=0)
a_j z^j` with `a_j = (-1)^(xi_j)`, `alpha = 128/243`, `F_2 = F(alpha)` in
`Q_2` (convergent, a 2-adic unit). The depth germ is `d = 2 + mu(xi)` with
the pair-balancing map of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/collision_face_ceiling/_index|collision_face_ceiling]]
section 4b. For `r >= 1`:

- `M_r` is the `r x (2r+1)` integer matrix with entries `a_(j-k)`,
  `j = 2r+1, ..., 3r`, `k = 0, ..., 2r`. It depends on `a_1, ..., a_(3r)`
  only.
- `Lambda_r = ker_Z M_r`, identified with the integer polynomials `Q` of
  degree at most `2r` with `[QF]_j = 0` for `2r+1 <= j <= 3r`; these are
  exactly the denominators of the steady-drift lead's Lemma SP pairs, with
  no height restriction. `Lambda_r` is a saturated sublattice of `Z^(2r+1)`
  of rank `2r+1 - rank_Q M_r >= r+1`.
- For `Q` in `Lambda_r`, `P_Q` is the degree-`2r` truncation of `QF`, so
  `QF - P_Q = O(z^(3r+1))` with integer coefficients bounded by `||Q||_1`.
- `N_Q = 243^(2r) Q(alpha)` and `N_P = 243^(2r) P_Q(alpha)`, both integers.

Throughout, `115 = 243 - 128 = 5 * 23`, so `alpha = 1 (mod 115)` and
`243 = 128 (mod 115)`.

## 2. The forced value has denominator exactly 115

> **Lemma SM0 [cut].** If a positive integer `z` realizes `d`, then
> `F_2 = beta_z := -(27/2)(z + 154/115) = A/230` with `A = -27(115z+154)`;
> `A/2` is an integer and `gcd(A/2, 115) = 1`. In lowest terms
> `beta_z = (A/2)/115`.

*Proof.* The value is THEOREM U with `nu = z - 1` (I.5/(0.1): the realizer is
the seed plus one). A realizer has `v_2(z) = d_0 >= 2`, so `4 | z` and
`115z + 154 = 2 (mod 4)`, whence `v_2(115z+154) = 1` and `A/2` is an integer.
Modulo 5, `115z + 154 = 4`; modulo 23, `115z + 154 = 16`; and `27` and `2`
are units at both primes. ∎

## 3. Forcing, the 115 test, and Criterion SM

> **Lemma SM1 (forcing; the steady-drift lead's argument after (SP1)).**
> Suppose `F_2 = beta_z`. Let `Q` be in `Lambda_r` and
> `S = ||P_Q||_1 + ||Q||_1`. If
>
>     2^(21r+8) > (|A| + 230) * S * 243^(2r),                     (SM1)
>
> then `(A/2) N_Q = 115 N_P`.

*Proof.* Put `M := A N_Q - 230 N_P = 243^(2r) * 230 * (Q(alpha) F_2 -
P_Q(alpha))`. The bracket is the 2-adic value of `QF - P_Q`, a series of
order at least `3r+1` with integer coefficients, so its valuation is at
least `7(3r+1)`; with `v_2(230) = 1`, `v_2(M) >= 21r + 8`. Also `|M| <=
(|A| + 230) S 243^(2r)`. Under (SM1) the integer `M` is zero. ∎

Since `log_2 243 < 7.925`, (SM1) holds for every `Q` with `||Q||_inf <= H`
as soon as `21r + 8 > 2r log_2 243 + log_2((2r+1)(2r+2) H) + log_2(|A| +
230)`; for `H = 2^(c r)` with `c < 5` this is `r >= r_0(z) = O(1 + log z)`.
The SP bound `S_r = (2r+1)(2r+2)(4r+3)` sits far inside this budget.

> **Lemma SM2 (the 115 test [cut]).** If `(A/2) N_Q = 115 N_P` then
> `115 | Q(1)`.

*Proof.* `gcd(A/2, 115) = 1` gives `115 | N_Q`. Since `243 = 128 (mod 115)`,

    N_Q = sum_k q_k 128^k 243^(2r-k) = 128^(2r) Q(1)   (mod 115),

and `128` is a unit modulo 115. ∎

Two remarks. Reducing the order conditions modulo 2 (every `a_j` is odd)
gives `sum_k q_k = 0 (mod 2)`: `Q(1)` is always even, so the test is
`115 !| Q(1)/2`. And the test needs no `Q(alpha) != 0`: if `N_Q = 0` the
relation reads `0 = 115 N_P` and `115 | Q(1)` still holds. Neither the
denominator normalization SN nor any real-place estimate enters.

> **Theorem SM (conditional exclusion [cut]).** Let `xi` be a
> source word and fix `c < 5`. Suppose that for infinitely many `r` one of
> the following holds:
>
> (a) some `Q` in `Lambda_r` has `||Q||_inf <= 2^(c r)` and `115 !| Q(1)`;
>
> (b) `Lambda_r` contains integer vectors of height at most `2^(c r)`
> spanning its full rational kernel, and some `Q` in `Lambda_r`, of any height, has
> `115 !| Q(1)`.
>
> Then `d = 2 + mu(xi)` has no positive integer realizer. In (a) and (b) it
> suffices that `5 !| Q(1)` or `23 !| Q(1)`.

*Proof.* Suppose `z` realizes `d` and let `r >= r_0(z)` be one of the
levels. Under (a), SM1 and SM2 force `115 | Q(1)`, a contradiction. Under
(b), the map `ell(Q) = (A/2) N_Q - 115 N_P` is `Z`-linear on `Lambda_r`
(`P_Q` is linear in `Q`) and vanishes, by SM1, on the stipulated spanning
set. Its rational-linear extension therefore vanishes on `Lambda_r (x) Q`,
hence on all of `Lambda_r`; SM2 applies to the arbitrary-height `Q`.
At a full-rank level the spanning set needs `r+1` independent vectors.
At lower rank it must span the larger kernel; merely having `r+1`
independent vectors would not suffice. ∎

Form (b) separates the two halves of the problem: the *existence* of a
kernel vector with `115 !| Q(1)` at infinitely many levels, settled in
section 5 for every aperiodic source word, and the *height* of a spanning
set, which is the remaining gap (section 6). Form (a) is the shape the
existing driver's witnesses take.


[cut]

## 5. Witness levels are infinite: Lemma J

Call level `r` **trapped over a field `K`** if the all-ones vector lies in
the `K`-row space of `M_r`, equivalently if `Q(1) = 0` for every `Q` in
`ker_K M_r`; over `Q` this says `g_r := gcd{Q(1) : Q in Lambda_r} = 0`.
Call it **full over `K`** if `rank_K M_r = r`.

**Reduction to the integer kernel.** Let `p` be an odd prime. Since
`Lambda_r` is saturated, its reduction modulo `p` is an `F_p`-subspace of
`ker_(F_p) M_r` of dimension `rank Lambda_r`; if `r` is full over `F_p` the
two coincide. If moreover `r` is not trapped over `F_p`, some vector of
`ker_(F_p) M_r` has nonzero coordinate sum, and any integer lift in
`Lambda_r` is a `Q` with `p !| Q(1)`.

**Linear complexity.** Write `g_n = a_n - a_(n-1)` for `n >= 2` (values in
`{0, +-2}`). For a field `K` and `N >= 1` let `L_g(N)` be the `K`-linear
complexity of the finite sequence `g_2, ..., g_(N+1)`: the least `L` such
that `g_m = -sum_(i=1)^L c_i g_(m-i)` holds for all `L+2 <= m <= N+1` with
fixed `c_i` in `K` (`L = 0` for the zero sequence). Let `L_a(N)` be the same
for `a_1, ..., a_N` (recurrence required for `L+1 <= m <= N`).

> **Lemma J1 [cut].** Over any field `K`:
>
> (i) if `r` is trapped over `K`, then `L_g(3r-1-t) <= r-1-t` for some `t`
> in `[0, r-1]`;
>
> (ii) if `r` is not full over `K`, then `L_a(3r-t) <= r-1-t` for some `t`
> in `[0, r-1]`;
>
> (iii) `L_g(N-1) <= L_a(N)` for every `N >= 2`.
>
> Consequently, if `L_g(3r-1-t) >= r-t` for all `t` in `[0, r-1]`, then `r`
> is full and not trapped over `K`.

*Proof.* (i) Trapped means there is `lambda` in `K^r` with `sum_(j=2r+1)^(3r)
lambda_j a_(j-k) = 1` for all `k` in `[0, 2r]`. Put `mu_i := lambda_(3r-i)`
for `0 <= i <= r-1`, so that `sum_(i=0)^(r-1) mu_i a_(n-i) = 1` for all `n`
in `[r, 3r]` (substitute `k = 3r - n`; the indices `n - i` lie in `[1, 3r]`).
Differencing consecutive `n` gives `sum_(i=0)^(r-1) mu_i g_(n-i) = 0` for
`n` in `[r+1, 3r]`, where every index `n - i` is at least `2`. Let `t` be
the least index with `mu_t != 0` and divide by `mu_t`: with `m = n - t`,

    g_m = -sum_(s=1)^(r-1-t) (mu_(t+s)/mu_t) g_(m-s)   for r+1-t <= m <= 3r-t.

Padding with zero coefficients, this is a recurrence of order `r-1-t` valid
on exactly the range `[(r-1-t)+2, 3r-t]` that the definition of the linear
complexity of `g_2, ..., g_(3r-t)` requires; so `L_g(3r-1-t) <= r-1-t`.
(ii) Not full means the same with right-hand side `0` in place of `1`:
`sum_i mu_i a_(n-i) = 0` for `n` in `[r, 3r]`, and the same peeling gives a
recurrence of order `r-1-t` for `a` valid on `[r-t, 3r-t] = [(r-1-t)+1,
3r-t]`, so `L_a(3r-t) <= r-1-t`. (iii) If `a_m = -sum_(i=1)^L c_i a_(m-i)`
for `L+1 <= m <= N`, then subtracting the relation at `m-1` gives `g_m =
-sum c_i g_(m-i)` for `L+2 <= m <= N`, which is the defining range for
`g_2, ..., g_N`. The consequence combines (i), (ii) and (iii):
`L_a(3r-t) >= L_g(3r-1-t) >= r-t`. ∎

The truncation in (i) is necessary: a recurrence may hold with `mu_0 = 0`.
A window periodic except at one end can be trapped while its untruncated
difference window has large complexity (`++++++++-` at `r = 3`). Only the
stated implications are used.

> **Lemma J2 (Berlekamp-Massey jumps; standard, cited).** For a sequence
> over a field `K`, the profile `N -> L(N)` is nondecreasing, and `L(N+1)`
> is either `L(N)` or `N + 1 - L(N)`, the latter only when `2L(N) <= N`.
> If `L(N)` is eventually constant, the sequence satisfies one fixed
> recurrence from some point on (uniqueness of the minimal recurrence when
> `2L <= N`), i.e. it is a linear recurring sequence over `K`.

This is [Massey's shift-register synthesis theorem](https://crypto.stanford.edu/~mironov/cs359/massey.pdf),
IEEE Trans. Inform. Theory 15 (1969), 122–127: Theorem 2 gives the length
update and Theorem 3 gives uniqueness once `2L<=N`. [cut]
For the eventual-constancy consequence one may also use that the affine
spaces of recurrence coefficients of a fixed bounded order are nested:
a decreasing sequence of nonempty affine subspaces in finite dimension
stabilizes, giving one recurrence for the infinite sequence.

> **Lemma J (jump levels [cut]).** Let `xi` be aperiodic and `K` be
> `Q`, `F_5` or `F_23`. Then `(g_n)_(n>=2)` is not a linear recurring
> sequence over `K`, its `K`-complexity profile has infinitely many jumps,
> and for every jump index `N_1` (i.e. `L_g(N_1+1) > L_g(N_1)`) the level
>
>     r* = ceil((N_1 + 1)/2)
>
> is full and not trapped over `K`. For `K = F_p` there is then `Q` in
> `Lambda_(r*)` with `p !| Q(1)`.

*Proof.* Over `F_p` a linear recurring sequence is eventually periodic. If
`g mod p` had eventual period `P` from `N_0` on, then `a_(n+P) - a_n =
sum_(i=n+1)^(n+P) g_i` would be a constant `S mod p` for `n >= N_0`, so
`a_(n+pP) = a_n (mod p)`; as `1 != -1 (mod p)`, `a` and hence `xi` would be
eventually periodic. Over `Q`, a linear recurring sequence with values in
the finite set `{0, +-2}` has finitely many state vectors `(g_n, ...,
g_(n+L-1))`, so it is eventually periodic, and then `a_(n+P) - a_n` is a
constant integer for large `n`, which boundedness forces to be `0`; again
`xi` would be eventually periodic. Hence `L_g(N) -> oo` with infinitely
many jumps (Lemma J2). At a jump index `N_1`, Lemma J2 gives `2L_g(N_1) <=
N_1` and `L_g(N_1+1) = N_1 + 1 - L_g(N_1) >= N_1/2 + 1`. For `t` in `[0,
r*-1]`, `3r* - 1 - t >= 2r* >= N_1 + 1`, so by monotonicity `L_g(3r*-1-t) >=
N_1/2 + 1 >= r* >= r* - t`, using `r* <= (N_1+2)/2`. Lemma J1 concludes,
and the reduction paragraph produces the integer witness. ∎

Lemma J settles the existence half of Theorem SM(b) for the whole aperiodic
pair-balanced class separately over each prime. Their jump-index sets need
not coincide. It is a finite-sequence
statement: the levels `r*` are computable from the prefix, and the driver
in section 9 verifies them on the named families.

## 6. The height gap, the conditional theorem, and what is unconditional

> **Theorem (whole-class exclusion, conditional on heights [cut]).**
> Let `xi` be aperiodic. If for some `c < 5` and infinitely many jump levels
> `r` of Lemma J (over `F_5` or `F_23`) the `(r+1)`-th successive minimum of
> `Lambda_r` in the sup norm satisfies `lambda_(r+1)(Lambda_r) <= 2^(c r)`,
> then `2 + mu(xi)` has no positive integer realizer.

*Proof.* Theorem SM(b) with Lemma J. ∎


[cut]

**The gap.** The hypothesis is a statement about the shortest spanning set
of the SP kernel lattice at jump levels. Nothing here proves it for an
arbitrary aperiodic word. A useful unconditional spanning bound is elementary:

> **Lemma CM (minor spanning bound [cut]).** If `M_r` has rank `r`,
> then `Lambda_r` contains `r+1` linearly independent integer vectors of
> sup norm at most
>
>     H_r = r^(r/2) / 2^(r-1).                                  (CM)

*Proof.* Choose an invertible `r` by `r` column minor `B`, with determinant
`Delta`. For each of the `r+1` remaining columns `b`, put `Delta` in its
free coordinate and `-adj(B)b` in the pivot coordinates. These are kernel
vectors; their distinct nonzero free coordinates make them independent.
Every coordinate is an `r` by `r` determinant with entries in `{−1,1}`.
Subtracting its first row from every other row shows divisibility by
`2^(r-1)`, so divide the entire vector by this factor. Hadamard's inequality
bounds each original coordinate by `r^(r/2)`. The divided vectors prove
(CM). They need only span over `Q`; an integral basis is unnecessary. ∎

Thus `lambda_(r+1)<=H_r`. Its logarithm is
`(r/2)log_2 r-r+1`, which still eventually exceeds every fixed multiple of
`r`. The bound improves the finite effective range but does not close the
unbounded height gap.

**A precise end-defect obstruction.** Let `a_1,...,a_(3r-1)` repeat a
period-`r` pattern `pi`, and flip the last symbol `a_(3r)`. Write
`delta=-2pi_(r-1)`, `C_(i,s)=pi_((i-s) mod r)`, and suppose `C` is
invertible. Fold a kernel vector by `b_s=sum_(k=s mod r) q_k`. Its exact
system is

    C b = -delta q_0 e_(r-1).                                  (EF)

Consequently the level is full over `Q`, and `q_0=0` forces `b=0` and
`Q(1)=0`. The `q_0=0` kernel has the `r` independent height-one vectors
`z^i(1-z^r)`, `1<=i<=r`, as a basis. The least positive possible `q_0` is
the least common multiple of the denominators of
`-delta C^(-1)e_(r-1)`; call it `g_0`. It divides
`|det C|/2^(r-1)` by the same minor divisibility used in CM. Every spanning
set therefore has a vector of height at least `g_0`.

The seed-specified finite witnesses in section 9 (their patterns are fixed
by PRNG seeds recorded in the evidence driver) have `g_0=27,234,6208` at
`r=9,12,16`, respectively, while being full and untrapped. They refute
"many independent height-one annihilators force a rank defect or a trap."
A determinant upper bound does not give a lower bound on `g_0`; these
witnesses do not prove that `g_0>2^(5r)` at arbitrarily large levels.
Nor does a small LLL basis in four interior-defect examples prove a general
interior-defect height law. The unbounded selection, at the jump levels or
other sufficiently controlled windows, is still the target.

> **Proposition EF28 (finite modular-selection obstruction [cut]).**
> At `r=28` there is a specified source prefix whose level is full and
> untrapped over `F_5`, but every pair satisfying SP's exact bounds has
> `Q(1)=0`. [cut]

Use the following period-28 pattern for `a_1,...,a_83` and flip `a_84`
as in (EF); `a_0` is arbitrary:

    pi = (1,-1,-1,-1,1,-1,1,1,1,-1,-1,-1,1,-1,
          -1,-1,1,1,-1,-1,-1,1,-1,1,-1,-1,1,-1).

*Proof.* Here `delta=2`, `sum pi=-6`, and the circulant `C` has
`det C=3 (mod 5)`. The following integer vector, with `g_0=13306782`,
satisfies `Cw=-2g_0 e_27` and `gcd(g_0,w_0,...,w_27)=1`:

    w = (2438387,3311675,-1048741,-1467509,3680951,2375357,-5177143,
         1830055,5736101,-1212529,-1759603,4020847,2830619,-3756727,
         1562861,5059357,-2215435,-2560063,4584785,-1190777,-7168813,
         -1395709,3635243,-4394483,-3084013,5455793,420395,-6075287).

Thus (EF) gives `b=q_0 w/g_0`, whose integrality is equivalent to
`g_0|q_0`. The displayed identities are checked by exact integer
multiplication in the driver. Since `g_0>S_28=380190`, an SP pair must
have `q_0=0`, hence `b=0` and `Q(1)=0`. Over `F_5`, however, invertibility
of `C` makes the level full and permits `q_0=1`. Summing (EF) gives
`(-6)Q(1)=-2q_0`, so that kernel vector has nonzero sum. The level is
untrapped.



[cut]

EF28 refutes the specified assertion that a full, untrapped level always
contains an SP-bounded modular witness. It constrains the exact-SP
selection rule alone: it neither identifies this level as a jump level nor
rules out witnesses inside Theorem SM's broader `2^(c r)` budget, at this
level or at any other level of any extension. It complements CM's general
spanning bound without providing an asymptotic counterexample to the
height hypothesis.


[cut]

> **Proposition SE (effective realizer bound [cut]).** Let `H >= 1`.
> If `Lambda_r(xi)` has a spanning set over `Q` consisting of integer
> vectors of height at most `H` and some `Q'` with `115 !| Q'(1)`, then
> every positive integer realizer `z` of any germ `2 + mu(xi')` with
> `xi'_n = xi_n` for `1 <= n <=
> 3r` satisfies
>
>     27(115z + 154) + 230 >= 2^(21r+8) / ((2r+1)(2r+2) H 243^(2r)).      (SE)

*Proof.* `Lambda_r` and `Q'` depend only on `a_1, ..., a_(3r)`, and for any
`Q` of height at most `H`, `||P_Q||_1 + ||Q||_1 <= (2r+1)(2r+2) H`
whatever `a_0` is. If (SE) failed, (SM1) would hold for every vector of the
spanning set, and Theorem SM(b)'s proof gives a contradiction at this level.
∎

> **Corollary SH (unconditional at jump levels [cut]).** At every jump
> level `r` of Lemma J over `F_5` or `F_23`, every positive integer realizer
> of every germ agreeing with `xi` on source positions `1,...,3r`
> satisfies (SE) with `H=ceil(r^(r/2)/2^(r-1))`.

*Proof.* CM supplies the spanning set, and Lemma J supplies `Q'`. ∎

For example, at jump levels `r=32,64,1800`, the bound respectively requires
`z>2^100`, `z>2^182`, `z>2^1310`. These are exact comparisons of (SE),
including the integer ceiling on `H`, checked in the driver. They apply
only when that particular level is a jump level of the source; no such
level in a prescribed finite range is guaranteed for every aperiodic word.
The right side of (SE) eventually becomes small with this general height
bound, so these finite prefix bounds do not prove an infinite exclusion.

## 7. Wall tests

*Twin.* Changing the deposit to `-1/2` reflects the unique 2-adic block
seed. Under the same seed identity, a twin realizer `z^-` therefore forces
`F_2=(27/2)(z^- - 154/115)=A^-/230`, where
`A^-=27(115z^- -154)`. Since `4|z^-`, the integer `A^-/2` is coprime to
115. SM1 uses `|A^-|+230`; SM2 and Theorem SM then give the same conditional
exclusion on the aperiodic pair-balanced class. This says nothing about
the periodic twin code `(110)^oo`, which is outside that class.
*Ghost.* Deleting the `+1` deletes U and the
forced value; SM has no content on the deposit-free class, so it reads
deposits, not drift. *Creature.* [cut] SM is
consistent with them in both directions: for `xi = 0^oo` every kernel
vector is `(1-z)h`, `Q(1) = 0`, and SM is silent, as it must be since `F_2 =
243/115` has denominator 115 [cut]; for the alternating code `Q = (1+z)h`, `Q(1) = 2h(1)`, and
the modular witness reflects the different denominator of `F_2=243/371`.
These are arithmetic controls, not new periodic-code results. SM is a
denominator test and proves no irrationality. *Fences.* No cylinder counting
and no class-wide virtual height enter; counts appear only in Lemma SP's
construction of small kernel vectors, which SM(b) does not even need.


[cut]

The remaining requirement is short spanning sets, or short modular
witnesses directly, at infinitely many usable levels for each aperiodic
source. CM supplies a general height bound; it does not have the necessary
asymptotic size. EF disproves one proposed explanation of short vectors,
but supplies no theorem classifying every large successive minimum by
end defects. Such a structural classification and a level-selection
argument would each require a proof. A candidate height law is tested
against the retained end-defect witnesses (`g_0 = 27, 234, 6208` at
`r = 9, 12, 16`), the interior-defect witnesses (`r = 14, 18`, spanning
height at most `2`) and EF28 before it is recorded here: each witness is
either outside the law's stated scope for a stated reason, or the law is
wrong.


[cut]
