89.1

# O3.d obligation map: Garcia--Tal Fundamental Lemma 3 at \((m,d)=(3,2)\)

Source custody was rechecked in this session with

```sh
(cd .fractal/main.collatz.verify_garcia_tal/frozen/garcia_tal_dossier &&
 shasum -a 256 -c MANIFEST.sha256)
```

and every manifest entry printed `OK`. Line citations below refer to the
custody-frozen `source_numbered.txt`.

## Checkpoint

**SYNCHRONIZED: YES — source lines 153--158 fix the single iterate
\(N=\lfloor\log_d k\rfloor\) in the lemma's conclusion; lines 173--176 apply
Proposition 2 at that same \(N\), then Lemma 2 at that same \(N\), obtaining
\(H^N(s_1+z\beta)=H^N(s_2+z\beta)\).**

Thus the paper does not merely produce \(H^r(a)=H^s(b)\) at unequal times.
Its collision is exactly `SynchronouslyCollides H a b`, witnessed by the
common iterate `N`. This is the same-window image-count pigeonhole required by
the staged reduction.

Claim label: **candidate proof awaiting adversarial audit**. Support is the
quoted, custody-checked source lines above; the planned Lean declaration
`fundamentalLemma3` will make the mathematical transport kernel-checkable.

## Paper step to Lean obligation

Throughout, let

```lean
N     : ℕ
beta  := 2 ^ N
W     : Finset ℕ              -- exactly A ∩ [x,x+k)
Q     : ℕ                     -- the Proposition-2 threshold
```

and use only `Collatz.Core` and Mathlib.

### 1. Dyadic interval cover (source lines 159--161)

Paper assertion:

\[
 z_1\beta<x\le(z_1+1)\beta,\quad x\le y<x+k,\quad \beta\le k
\]

implies that one of
\[
 y-z_1\beta,\qquad y-(z_1+1)\beta
\]
lies in \([1,k]\).

Lean shape:

```lean
theorem interval_residual_dichotomy
    {x k beta z y : ℕ}
    (hxpos : 0 < x) (hkpos : 0 < k) (hbeta : beta ≤ k)
    (hzlo : z * beta < x) (hzhi : x ≤ (z + 1) * beta)
    (hylo : x ≤ y) (hyhi : y < x + k) :
    (1 ≤ y - z * beta ∧ y - z * beta ≤ k) ∨
    (1 ≤ y - (z + 1) * beta ∧ y - (z + 1) * beta ≤ k)
```

The proof is the source argument made explicit: use the first residual when it
is at most \(k\); otherwise it exceeds \(\beta\), so the second residual is
positive, and `hyhi` plus `hzhi` bounds it by \(k-1\).

**Boundary repair.** The printed `z₁ ∈ N*` at line 159 is false when
\(x\le\beta\). Take
\[
z_1=\left\lfloor\frac{x-1}{\beta}\right\rfloor\in\mathbb N.
\]
Then \(z_1\beta<x\le(z_1+1)\beta\), including \(z_1=0\). The zero translation
is the identity. This is the repair recorded in `AUDIT.md:59--61`.

Lean shape:

```lean
theorem exists_dyadic_anchor {x beta : ℕ}
    (hx : 0 < x) (hbeta : 0 < beta) :
    ∃ z : ℕ, z * beta < x ∧ x ≤ (z + 1) * beta
```

### 2. First pigeonhole: choose one translation (source lines 162--166)

Split `W` according to the branch selected by
`interval_residual_dichotomy`; on either side the translation
`y ↦ y - z*beta` is injective. If

\[
\#W>2(N+1)Q,
\]

one translated residual finset has more than \((N+1)Q\) elements, all in
\([1,k]\).

Lean shape:

```lean
theorem exists_large_translated_residual
    (hW : ∀ y ∈ W, x ≤ y ∧ y < x + k)
    (hbeta : beta ≤ k)
    (hzlo : z * beta < x) (hzhi : x ≤ (z + 1) * beta)
    (hlarge : 2 * ((N + 1) * Q) < W.card) :
    ∃ (shift : ℕ) (B : Finset ℕ),
      (shift = z ∨ shift = z + 1) ∧
      (N + 1) * Q < B.card ∧
      (∀ s ∈ B, 1 ≤ s ∧ s ≤ k) ∧
      (∀ s ∈ B, s + shift * beta ∈ W)
```

The final membership clause is essential for transporting the eventual
collision back into the *original window*.

**Additional source repair found in this attack.** The printed definition at
lines 163--166 takes

\[
B=\{1\le s\le k:\exists q\in A,\ q-z\beta=s\},
\]

with `q ∈ A` but not `q ∈ A ∩ [x,x+k)`. As printed, Proposition 2 may choose
residuals supplied by points of \(A\) outside the target window, so line 177
proves only \(r_i\in A\), not the lemma's required
\(r_i\in A\cap[x,x+k)\). The local repair is to define `B` using
`q ∈ W = A ∩ [x,x+k)`. The first pigeonhole still holds because its inputs
already come from `W`, and then `s + shift*beta ∈ W` is immediate. This is a
proof-text omission, not an architectural obstruction, but it must appear in
the statement-correspondence note.

Claim label: **candidate proof awaiting adversarial audit**. The gap is local
and the corrected statement above is the one to compile.

### 3. Second pigeonhole: one parity-count fibre (source lines 169--172)

For the shortcut map, the paper's
\(\ell(s,N)\) counts even steps, whereas Core's `oddSteps s N` counts odd
steps. Equality of either count is equivalent because their sum is `N`.
Use the Core-facing odd count.

Lean shapes:

```lean
theorem oddSteps_le (s N : ℕ) : oddSteps s N ≤ N

theorem exists_large_oddSteps_fiber
    (hlarge : (N + 1) * Q < B.card) :
    ∃ q : ℕ, q ≤ N ∧
      Q < (B.filter fun s => oddSteps s N = q).card
```

This is the \((N+1)\)-box pigeonhole. The filtered fibres partition `B`.

### 4. Proposition 2 input (source lines 140--146, invoked at 173--174)

O3.d consumes Proposition 2 through the following exact interface:

```lean
collisionCore :
  ∀ B : Finset ℕ,
    (∀ s ∈ B, 1 ≤ s ∧ s ≤ k) →
    Q < B.card →
    ∃ s₁ ∈ B, ∃ s₂ ∈ B,
      s₁ ≠ s₂ ∧ collatzT^[N] s₁ = collatzT^[N] s₂
```

The Heppner/drop census used to discharge this interface is O3.a--c, not part
of the geometric O3.d lemma. Keeping it as an explicit hypothesis makes the
O3.d theorem reusable and exposes exactly what the later assembly must supply.

### 5. Translation identity and collision transport (source Lemmas 1--2,
lines 108--129)

At \(d=2,m=3\), \(N-\ell(n,N)=\texttt{oddSteps n N}\). The exact specialized
identity is

```lean
theorem collatzT_iterate_add_mul_two_pow (n t N : ℕ) :
    collatzT^[N] (n + t * 2 ^ N) =
      collatzT^[N] n + t * 3 ^ oddSteps n N
```

and Lemma 2 becomes

```lean
theorem collatzT_collision_transport
    (himage : collatzT^[N] s₁ = collatzT^[N] s₂)
    (hcount : oddSteps s₁ N = oddSteps s₂ N) :
    collatzT^[N] (s₁ + z * 2 ^ N) =
      collatzT^[N] (s₂ + z * 2 ^ N)
```

Here the `+1` sign enters at every odd step of the induction, producing the
factor \(3\) in the shift term; the common parity-count fibre makes those
factors match on the two sides. This is the plan's named sign-site.

### 6. Fundamental Lemma 3, repaired and specialized (source lines 153--178)

Lean target:

```lean
theorem fundamentalLemma3
    (hx : 0 < x) (hk : 0 < k)
    (hbeta : 2 ^ N ≤ k)
    (hW : ∀ y, y ∈ W ↔ y ∈ A ∧ x ≤ y ∧ y < x + k)
    (hlarge : 2 * ((N + 1) * Q) < W.card)
    (collisionCore : ...)
    : ∃ r₁ ∈ W, ∃ r₂ ∈ W,
        r₁ ≠ r₂ ∧ collatzT^[N] r₁ = collatzT^[N] r₂
```

Construction: choose the repaired anchor `z`; apply the first pigeonhole to
obtain `B`; apply the second to obtain a large common-`oddSteps` fibre `B₁`;
apply `collisionCore` to `B₁`; set
\(r_i=s_i+z2^N\); recover `r_i ∈ W` from the corrected residual membership;
use `collatzT_collision_transport`.

The conclusion directly implies
`SynchronouslyCollides collatzT r₁ r₂` with witness `N`.

Claim label: **candidate proof awaiting adversarial audit** until the Lean
module compiles and its printed axiom lines are read.

## Attack close: compiled declarations

The target and both pigeonholes compiled in
`tmp/attack/O3dFundamental.lean`:

- first translation pigeonhole:
  `o3d_two_colour_pigeonhole` and
  `o3d_exists_large_translated_residual`;
- second parity-count pigeonhole:
  `o3d_range_pigeonhole` and
  `o3d_exists_large_oddSteps_fiber`;
- repaired Fundamental Lemma:
  `o3d_fundamentalLemma3`;
- exact raw synchronized conclusion:
  `o3d_fundamentalLemma3_synchronized`.

The fresh compiler log
`tmp/attack/fresh_driver/O3dFundamental.log` prints exactly the allowed
axioms `[propext, Classical.choice, Quot.sound]` for every declaration above.
There is no `sorry`, `native_decide`, custom axiom, or claim-surface
dependency.

The stretch then closed the fixed `GT6Census` target by a direct image census;
see `tmp/attack/component_correspondence.md`. The full scratch composition
also compiled as `o3d_garciaTalFloor`.

Closing claim label: **candidate proof awaiting adversarial audit**. This
ATTACK seat asserts no tier; CONVERGE and RESOLVE own independent verification.
