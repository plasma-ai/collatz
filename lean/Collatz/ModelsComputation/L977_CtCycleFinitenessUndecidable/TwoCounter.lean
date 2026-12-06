import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Flowcharts

/-!
# Flowcharts on two counters

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. `toTwo P R` compiles a flowchart `R` whose counters are
read below `P.length` into a flowchart on two counters: counter `0` carries
`u · ∏ P[j] ^ v j` (`x`) and counter `1` is scratch (`y`). Each state `q` of
`R` owns the block of states `q * bsz P + ℓ`, `ℓ < bsz P`; its entry
`q * bsz P` tests `x > 0` and `y = 0`, then runs the fragment of `R.fwd q`:

* `inc i t` — multiply `x` by `p = P[i]` (two transfer loops);
* `dec i t` — divide `x` by `p` into `y` with the remainder in the state, then
  move `y` back; a nonzero remainder stops;
* `test i t₀ t₁` — the same division followed by one of two mirror copies,
  which rebuild `x` and merge the nonzero remainders (`t₀`) and the zero one
  (`t₁`) reversibly;
* `stop` — no step.

A state whose `R.bwd` is a join on counter `i` enters through the mirror of
`test`: two divisions (zero and positive exponent) feeding one mirror copy.
The block's local states are the constructors of `Loc`, coded `tag + 34 · c`.
This file defines the compiler and proves it well-formed (`toTwo_wf`).
-/

namespace Collatz.CtCycleFiniteness

/-- The local states of a block. -/
inductive Loc
  | e | a | dX | dY
  | fr (c : ℕ) | fd (c : ℕ) | fg | fz (c : ℕ)
  | mh1 | mm1 | mi (c : ℕ) | mh2 | mm2 | mk
  | vh | vm | vk
  | pr (c : ℕ) | pg | pd
  | zr (c : ℕ) | zg | zd
  | jzr (c : ℕ) | jzd (c : ℕ) | jzg | jzx
  | jpr (c : ℕ) | jpd (c : ℕ) | jpg | jpx (c : ℕ)
  | jr (c : ℕ) | jg | jd
  deriving DecidableEq

namespace Loc

/-- The kind of a local state. -/
def tag : Loc → ℕ
  | e => 0 | a => 1 | dX => 2 | dY => 3
  | fr _ => 4 | fd _ => 5 | fg => 6 | fz _ => 7
  | mh1 => 8 | mm1 => 9 | mi _ => 10 | mh2 => 11 | mm2 => 12 | mk => 13
  | vh => 14 | vm => 15 | vk => 16
  | pr _ => 17 | pg => 18 | pd => 19
  | zr _ => 20 | zg => 21 | zd => 22
  | jzr _ => 23 | jzd _ => 24 | jzg => 25 | jzx => 26
  | jpr _ => 27 | jpd _ => 28 | jpg => 29 | jpx _ => 30
  | jr _ => 31 | jg => 32 | jd => 33

/-- The remainder index of a local state, `0` for the unindexed ones. -/
def idx : Loc → ℕ
  | fr c | fd c | fz c | mi c | pr c | zr c | jzr c | jzd c | jpr c | jpd c | jpx c | jr c => c
  | _ => 0

/-- The code of a local state within its block. -/
def code (l : Loc) : ℕ := l.tag + 34 * l.idx

/-- Decode a local code. -/
def ofCode (m : ℕ) : Option Loc :=
  match m % 34 with
  | 0 => if m / 34 = 0 then some e else none
  | 1 => if m / 34 = 0 then some a else none
  | 2 => if m / 34 = 0 then some dX else none
  | 3 => if m / 34 = 0 then some dY else none
  | 4 => some (fr (m / 34))
  | 5 => some (fd (m / 34))
  | 6 => if m / 34 = 0 then some fg else none
  | 7 => some (fz (m / 34))
  | 8 => if m / 34 = 0 then some mh1 else none
  | 9 => if m / 34 = 0 then some mm1 else none
  | 10 => some (mi (m / 34))
  | 11 => if m / 34 = 0 then some mh2 else none
  | 12 => if m / 34 = 0 then some mm2 else none
  | 13 => if m / 34 = 0 then some mk else none
  | 14 => if m / 34 = 0 then some vh else none
  | 15 => if m / 34 = 0 then some vm else none
  | 16 => if m / 34 = 0 then some vk else none
  | 17 => some (pr (m / 34))
  | 18 => if m / 34 = 0 then some pg else none
  | 19 => if m / 34 = 0 then some pd else none
  | 20 => some (zr (m / 34))
  | 21 => if m / 34 = 0 then some zg else none
  | 22 => if m / 34 = 0 then some zd else none
  | 23 => some (jzr (m / 34))
  | 24 => some (jzd (m / 34))
  | 25 => if m / 34 = 0 then some jzg else none
  | 26 => if m / 34 = 0 then some jzx else none
  | 27 => some (jpr (m / 34))
  | 28 => some (jpd (m / 34))
  | 29 => if m / 34 = 0 then some jpg else none
  | 30 => some (jpx (m / 34))
  | 31 => some (jr (m / 34))
  | 32 => if m / 34 = 0 then some jg else none
  | 33 => if m / 34 = 0 then some jd else none
  | _ => none

lemma tag_lt (l : Loc) : l.tag < 34 := by cases l <;> simp [tag]

lemma code_mod (l : Loc) : l.code % 34 = l.tag := by
  rw [code, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt l.tag_lt]

lemma code_div (l : Loc) : l.code / 34 = l.idx := by
  rw [code, Nat.add_mul_div_left _ _ (by norm_num), Nat.div_eq_of_lt l.tag_lt, zero_add]

lemma ofCode_code (l : Loc) : ofCode l.code = some l := by
  unfold ofCode
  rw [code_mod, code_div]
  cases l <;> simp [tag, idx]

lemma code_of_ofCode {m : ℕ} {l : Loc} (h : ofCode m = some l) : l.code = m := by
  have hm := Nat.mod_add_div m 34
  have hlt := Nat.mod_lt m (show 0 < 34 by norm_num)
  unfold ofCode at h
  split at h <;> (try split_ifs at h) <;> simp only [Option.some.injEq, reduceCtorEq] at h <;>
    subst h <;> simp only [code, tag, idx] <;> omega

lemma code_inj {l l' : Loc} (h : l.code = l'.code) : l = l' := by
  have := ofCode_code l
  rw [h, ofCode_code] at this
  exact (Option.some.inj this).symm

end Loc

section defs

variable (P : List ℕ) (R : Flow)

/-- The prime of counter `i`, `2` past the list. -/
def pp (i : ℕ) : ℕ := P.getD i 2

/-- A bound on the primes. -/
def pm : ℕ := P.foldr max 2

/-- The block size. -/
def bsz : ℕ := 34 * (pm P + 1)

/-- The state of local state `l` in the block of `q`. -/
def st (q : ℕ) (l : Loc) : ℕ := q * bsz P + l.code

/-- The prime of the counter that state `q`'s forward instruction reads. -/
def fp (q : ℕ) : ℕ := pp P (R.fwd q).ctr

/-- The prime of the counter that state `q`'s join reads. -/
def bp (q : ℕ) : ℕ := pp P (R.bwd q).ctr

/-- State `q`'s fragment is an increment. -/
def isInc (q : ℕ) : Bool := match R.fwd q with | .inc _ _ => true | _ => false

/-- State `q`'s fragment is a decrement. -/
def isDec (q : ℕ) : Bool := match R.fwd q with | .dec _ _ => true | _ => false

/-- State `q`'s fragment is a test. -/
def isTest (q : ℕ) : Bool := match R.fwd q with | .test _ _ _ => true | _ => false

/-- State `q`'s fragment starts with a division. -/
def isDM (q : ℕ) : Bool := isDec R q || isTest R q

/-- State `q` is entered through a join. -/
def isJoin (q : ℕ) : Bool := match R.bwd q with | .join _ _ _ => true | _ => false

/-- The state of `s`'s fragment that leaves toward `t`, by a zero test of `y`. -/
def exitSt (s t : ℕ) : ℕ :=
  match R.fwd s with
  | .inc _ _ => st P s .mh2
  | .dec _ _ => st P s .vh
  | .test _ t₀ _ => if t = t₀ then st P s (.zr 0) else st P s (.pr 0)
  | .stop => st P s .e

/-- The state of `t`'s block that the edge from `q` enters. -/
def port (t q : ℕ) : ℕ :=
  match R.bwd t with
  | .join _ s₀ _ => if q = s₀ then st P t (.jzr 0) else st P t (.jpr 0)
  | _ => st P t .e

/-- The forward instruction of a local state of `q`'s block. -/
def fwdA (q : ℕ) : Loc → Fwd
  | .e => if R.fwd q = .stop then .stop else .test 0 (st P q .dX) (st P q .a)
  | .a =>
    match R.fwd q with
    | .inc _ _ => .test 1 (st P q .mh1) (st P q .dY)
    | .dec _ _ => .test 1 (st P q (.fr 0)) (st P q .dY)
    | .test _ _ _ => .test 1 (st P q (.fr 0)) (st P q .dY)
    | .stop => .stop
  | .dX => .stop
  | .dY => .stop
  | .fr c =>
    if isDM R q ∧ c < fp P R q then
      .test 0
        (if c = 0 then (if isDec R q then st P q .vh else st P q (.pr 0))
          else (if isDec R q then st P q (.fz c) else st P q (.zr c)))
        (st P q (.fd c))
    else .stop
  | .fd c =>
    if isDM R q ∧ c < fp P R q then
      .dec 0 (if c + 1 < fp P R q then st P q (.fr (c + 1)) else st P q .fg)
    else .stop
  | .fg => if isDM R q then .inc 1 (st P q (.fr 0)) else .stop
  | .fz _ => .stop
  | .mh1 => if isInc R q then .test 0 (st P q .mh2) (st P q .mm1) else .stop
  | .mm1 => if isInc R q then .dec 0 (st P q (.mi 0)) else .stop
  | .mi c =>
    if isInc R q ∧ c < fp P R q then
      .inc 1 (if c + 1 < fp P R q then st P q (.mi (c + 1)) else st P q .mh1)
    else .stop
  | .mh2 =>
    match R.fwd q with
    | .inc _ t => .test 1 (port P R t q) (st P q .mm2)
    | _ => .stop
  | .mm2 => if isInc R q then .dec 1 (st P q .mk) else .stop
  | .mk => if isInc R q then .inc 0 (st P q .mh2) else .stop
  | .vh =>
    match R.fwd q with
    | .dec _ t => .test 1 (port P R t q) (st P q .vm)
    | _ => .stop
  | .vm => if isDec R q then .dec 1 (st P q .vk) else .stop
  | .vk => if isDec R q then .inc 0 (st P q .vh) else .stop
  | .pr c =>
    match R.fwd q with
    | .test _ _ t₁ =>
      if c = 0 then .test 1 (port P R t₁ q) (st P q .pg)
      else if c < fp P R q then .inc 0 (st P q (.pr (c - 1))) else .stop
    | _ => .stop
  | .pg => if isTest R q then .dec 1 (st P q .pd) else .stop
  | .pd => if isTest R q then .inc 0 (st P q (.pr (fp P R q - 1))) else .stop
  | .zr c =>
    match R.fwd q with
    | .test _ t₀ _ =>
      if c = 0 then .test 1 (port P R t₀ q) (st P q .zg)
      else if c < fp P R q then .inc 0 (st P q (.zr (c - 1))) else .stop
    | _ => .stop
  | .zg => if isTest R q then .dec 1 (st P q .zd) else .stop
  | .zd => if isTest R q then .inc 0 (st P q (.zr (fp P R q - 1))) else .stop
  | .jzr c =>
    if isJoin R q ∧ c < bp P R q then
      .test 0 (if c = 0 then st P q .jzx else st P q (.jr c)) (st P q (.jzd c))
    else .stop
  | .jzd c =>
    if isJoin R q ∧ c < bp P R q then
      .dec 0 (if c + 1 < bp P R q then st P q (.jzr (c + 1)) else st P q .jzg)
    else .stop
  | .jzg => if isJoin R q then .inc 1 (st P q (.jzr 0)) else .stop
  | .jzx => .stop
  | .jpr c =>
    if isJoin R q ∧ c < bp P R q then
      .test 0 (if c = 0 then st P q (.jr 0) else st P q (.jpx c)) (st P q (.jpd c))
    else .stop
  | .jpd c =>
    if isJoin R q ∧ c < bp P R q then
      .dec 0 (if c + 1 < bp P R q then st P q (.jpr (c + 1)) else st P q .jpg)
    else .stop
  | .jpg => if isJoin R q then .inc 1 (st P q (.jpr 0)) else .stop
  | .jpx _ => .stop
  | .jr c =>
    if isJoin R q ∧ c < bp P R q then
      (if c = 0 then .test 1 (st P q .e) (st P q .jg) else .inc 0 (st P q (.jr (c - 1))))
    else .stop
  | .jg => if isJoin R q then .dec 1 (st P q .jd) else .stop
  | .jd => if isJoin R q then .inc 0 (st P q (.jr (bp P R q - 1))) else .stop

/-- The successor of a mirror state `c` of the forward fragment. -/
def fPos (k : ℕ → Loc) (l : Loc) (q c : ℕ) : ℕ :=
  if c + 1 < fp P R q then st P q (k (c + 1)) else st P q l

/-- The successor of a mirror state `c` of the join fragment. -/
def bPos (q c : ℕ) : ℕ :=
  if c + 1 < bp P R q then st P q (.jr (c + 1)) else st P q .jd

/-- The backward annotation of a local state of `q`'s block. -/
def bwdA (q : ℕ) : Loc → Bwd
  | .e =>
    match R.bwd q with
    | .none => .none
    | .single s => .single (exitSt P R s q)
    | .join _ _ _ => .single (st P q (.jr 0))
  | .a => if R.fwd q = .stop then .none else .single (st P q .e)
  | .dX => if R.fwd q = .stop then .none else .single (st P q .e)
  | .dY => if R.fwd q = .stop then .none else .single (st P q .a)
  | .fr c =>
    if isDM R q ∧ c < fp P R q then
      (if c = 0 then .join 1 (st P q .a) (st P q .fg) else .single (st P q (.fd (c - 1))))
    else .none
  | .fd c => if isDM R q ∧ c < fp P R q then .single (st P q (.fr c)) else .none
  | .fg => if isDM R q then .single (st P q (.fd (fp P R q - 1))) else .none
  | .fz c => if isDec R q ∧ 0 < c ∧ c < fp P R q then .single (st P q (.fr c)) else .none
  | .mh1 => if isInc R q then .join 1 (st P q .a) (st P q (.mi (fp P R q - 1))) else .none
  | .mm1 => if isInc R q then .single (st P q .mh1) else .none
  | .mi c =>
    if isInc R q ∧ c < fp P R q then
      (if c = 0 then .single (st P q .mm1) else .single (st P q (.mi (c - 1))))
    else .none
  | .mh2 => if isInc R q then .join 0 (st P q .mh1) (st P q .mk) else .none
  | .mm2 => if isInc R q then .single (st P q .mh2) else .none
  | .mk => if isInc R q then .single (st P q .mm2) else .none
  | .vh => if isDec R q then .join 0 (st P q (.fr 0)) (st P q .vk) else .none
  | .vm => if isDec R q then .single (st P q .vh) else .none
  | .vk => if isDec R q then .single (st P q .vm) else .none
  | .pr c =>
    if isTest R q ∧ c < fp P R q then
      (if c = 0 then .join 0 (st P q (.fr 0)) (fPos P R .pr .pd q c)
        else .single (fPos P R .pr .pd q c))
    else .none
  | .pg => if isTest R q then .single (st P q (.pr 0)) else .none
  | .pd => if isTest R q then .single (st P q .pg) else .none
  | .zr c =>
    if isTest R q ∧ c < fp P R q then
      (if c = 0 then .single (fPos P R .zr .zd q c)
        else .join 0 (st P q (.fr c)) (fPos P R .zr .zd q c))
    else .none
  | .zg => if isTest R q then .single (st P q (.zr 0)) else .none
  | .zd => if isTest R q then .single (st P q .zg) else .none
  | .jzr c =>
    match R.bwd q with
    | .join _ s₀ _ =>
      if c < bp P R q then
        (if c = 0 then .join 1 (exitSt P R s₀ q) (st P q .jzg)
          else .single (st P q (.jzd (c - 1))))
      else .none
    | _ => .none
  | .jzd c => if isJoin R q ∧ c < bp P R q then .single (st P q (.jzr c)) else .none
  | .jzg => if isJoin R q then .single (st P q (.jzd (bp P R q - 1))) else .none
  | .jzx => if isJoin R q then .single (st P q (.jzr 0)) else .none
  | .jpr c =>
    match R.bwd q with
    | .join _ _ s₁ =>
      if c < bp P R q then
        (if c = 0 then .join 1 (exitSt P R s₁ q) (st P q .jpg)
          else .single (st P q (.jpd (c - 1))))
      else .none
    | _ => .none
  | .jpd c => if isJoin R q ∧ c < bp P R q then .single (st P q (.jpr c)) else .none
  | .jpg => if isJoin R q then .single (st P q (.jpd (bp P R q - 1))) else .none
  | .jpx c =>
    if isJoin R q ∧ 0 < c ∧ c < bp P R q then .single (st P q (.jpr c)) else .none
  | .jr c =>
    if isJoin R q ∧ c < bp P R q then
      .join 0 (if c = 0 then st P q (.jpr 0) else st P q (.jzr c)) (bPos P R q c)
    else .none
  | .jg => if isJoin R q then .single (st P q (.jr 0)) else .none
  | .jd => if isJoin R q then .single (st P q .jg) else .none

/-- The two-counter flowchart of `R`. -/
def toTwo : Flow where
  fwd n :=
    match Loc.ofCode (n % bsz P) with
    | some l => fwdA P R (n / bsz P) l
    | none => .stop
  bwd n :=
    match Loc.ofCode (n % bsz P) with
    | some l => bwdA P R (n / bsz P) l
    | none => .none

end defs

section basic

variable {P : List ℕ} {R : Flow}

lemma pp_le (i : ℕ) : pp P i ≤ pm P := by
  unfold pp pm
  induction P generalizing i with
  | nil => simp
  | cons p P ih =>
    cases i with
    | zero => simp
    | succ i => simp only [List.getD_cons_succ, List.foldr_cons]; exact (ih i).trans (le_max_right _ _)

lemma two_le_pp (hP : ∀ p ∈ P, p.Prime) (i : ℕ) : 2 ≤ pp P i := by
  unfold pp
  rcases Nat.lt_or_ge i P.length with h | h
  · rw [List.getD_eq_getElem _ _ h]
    exact (hP _ (List.getElem_mem h)).two_le
  · rw [List.getD_eq_default _ _ h]

lemma fp_le (q : ℕ) : fp P R q ≤ pm P := pp_le _
lemma bp_le (q : ℕ) : bp P R q ≤ pm P := pp_le _

lemma code_lt {l : Loc} (hl : l.idx ≤ pm P) : l.code < bsz P := by
  have := l.tag_lt
  unfold Loc.code bsz
  nlinarith

lemma st_div {q : ℕ} {l : Loc} (hl : l.idx ≤ pm P) : st P q l / bsz P = q := by
  unfold st
  rw [Nat.add_comm, Nat.add_mul_div_right _ _ (by unfold bsz; positivity),
    Nat.div_eq_of_lt (code_lt hl), zero_add]

lemma st_mod {q : ℕ} {l : Loc} (hl : l.idx ≤ pm P) : st P q l % bsz P = l.code := by
  unfold st
  rw [Nat.add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt (code_lt hl)]

lemma st_inj {q q' : ℕ} {l l' : Loc} (hl : l.idx ≤ pm P) (hl' : l'.idx ≤ pm P)
    (h : st P q l = st P q' l') : q = q' ∧ l = l' := by
  refine ⟨by rw [← st_div (q := q) hl, h, st_div hl'], Loc.code_inj ?_⟩
  rw [← st_mod (q := q) hl, h, st_mod hl']

lemma fwd_st {q : ℕ} {l : Loc} (hl : l.idx ≤ pm P) :
    (toTwo P R).fwd (st P q l) = fwdA P R q l := by
  simp only [toTwo, st_mod hl, Loc.ofCode_code, st_div hl]

lemma bwd_st {q : ℕ} {l : Loc} (hl : l.idx ≤ pm P) :
    (toTwo P R).bwd (st P q l) = bwdA P R q l := by
  simp only [toTwo, st_mod hl, Loc.ofCode_code, st_div hl]

/-- Every state is a local state of a block, or idle. -/
lemma toTwo_cases (n : ℕ) :
    (∃ q l, l.idx ≤ pm P ∧ n = st P q l) ∨
      ((toTwo P R).fwd n = .stop ∧ (toTwo P R).bwd n = .none) := by
  cases h : Loc.ofCode (n % bsz P) with
  | none => right; simp [toTwo, h]
  | some l =>
    left
    have hc := Loc.code_of_ofCode h
    have hlt : n % bsz P < bsz P := Nat.mod_lt _ (by unfold bsz; positivity)
    refine ⟨n / bsz P, l, ?_, ?_⟩
    · have : l.idx = l.code / 34 := l.code_div.symm
      rw [this, hc]
      unfold bsz at hlt ⊢
      omega
    · unfold st
      rw [hc, Nat.mul_comm]
      exact (Nat.div_add_mod n (bsz P)).symm

lemma st_entry_mod (q : ℕ) : st P q .e = q * bsz P := by simp [st, Loc.code, Loc.tag, Loc.idx]

end basic

end Collatz.CtCycleFiniteness
