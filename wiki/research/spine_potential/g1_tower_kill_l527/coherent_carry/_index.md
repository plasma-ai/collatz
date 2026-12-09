---
name: research/spine_potential/g1_tower_kill_l527/coherent_carry
desc: Complete-word source carries and actual-orbit depth payment for L527, with exact changing-cell identities and an open original-height odd bill.
tags: []
sources: []
created: 2026-10-29T16:53:56Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/coherent_carry

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/coherent_carry/depth_payment|depth_payment]]: Complete-word accumulated-depth payment through a finite actual-orbit potential, with exact endpoint prices and an open original-source bound.

[[research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/_index|evidence/]]: Exact source cells, depth-payment witnesses, repeated defects, late pd completions, primitive floors and full-future relay panels.

[[research/spine_potential/g1_tower_kill_l527/coherent_carry/failed_suppliers|failed_suppliers]]: Exact failures and paid repairs of local floors, moving poles, and harmonic carry potentials, with their remaining integrality gap.

[[research/spine_potential/g1_tower_kill_l527/coherent_carry/native_interfaces|native_interfaces]]: Canonical dual carries recover the original binary digits, and fixed-run relay contraction leaves an explicit growing-complexity gap.

[[research/spine_potential/g1_tower_kill_l527/coherent_carry/periodic_defects|periodic_defects]]: Repeated complete-word defects pay source height, but changing blocks have an exact unpaid quadratic switch and separate floors admit a ramp.

[[research/spine_potential/g1_tower_kill_l527/coherent_carry/phase_repairs|phase_repairs]]: Exact failures of local and cumulative virtual binary-phase payments, and the delayed-shift repair that motivates actual continuations.

[[research/spine_potential/g1_tower_kill_l527/coherent_carry/quotient_payment|quotient_payment]]: Exact source-normalized odd quotients retain growing ternary denominators and an unpaid signed switching sum.

[[research/spine_potential/g1_tower_kill_l527/coherent_carry/source_payment|source_payment]]: Equivalent cumulative depth payments, fresh-depth second moments, and the exact scope of contact and free-window obstructions.

***

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527's exclusion of divergent positive integer shortcut orbits whose tie-inclusive pd depths tend to infinity]].
This argument retains every intervening shallow letter and the same
original positive odd integer M. The
[[research/spine_potential/g1_tower_kill_l527/coherent_carry/depth_payment|accumulated-depth construction]]
supplies an H1 lower estimate and a finite actual-word potential whose
even-step price is exact. Its open step is an original-height upper
payment for the signed odd bill, including all changing-cell and
terminal terms. The known upper carry budget does not pay that bill.

The [equivalent source payments](source_payment.md) identify the
same open supplier as bounded accumulated depth or a fresh-depth
second-moment estimate. The [periodic defect](periodic_defects.md)
excludes two regular H1 test words but leaves quadratic switches
when its block changes. The [source-normalized odd quotient](quotient_payment.md)
keeps exact denominators and primitive content; separate floors
with arbitrary block memory still admit a formal H1 ramp.
These obstructions are scoped to the tested constructions. They
neither refute L527 nor prove that every source-aware potential fails.

## Complete prefix and bank equations

For the shortcut map $x\mapsto x/2$ on even integers and
$x\mapsto(3x+1)/2$ on odd integers, write $w_N$ for parity and set

$$
S_N=\sum_{k<N}w_k,\quad T_0=0,\quad
T_{N+1}=3^{w_N}T_N+w_N2^N,
\quad 2^N x_N=3^{S_N}M+T_N.
$$

The multiplier and normalized carry are
$\mu_N=3^{S_N}/2^N$ and $\tau_N=T_N/3^{S_N}$, so
$x_N=\mu_N(M+\tau_N)$. The carry increases by $1/(3\mu_N)$
on an odd letter and stays fixed on an even letter.

At any odd bank $N_j$, let $r_j$ be the least source residue modulo
$2^{N_j+1}$ and put $b_j=(3^{S_j}r_j+T_j)/2^{N_j}$.
The extra bit makes $b_j$ odd. For consecutive banks define

$$
K_j=N_{j+1}-N_j,\quad D_j=S_{j+1}-S_j,\quad
A_j=\frac{T_{j+1}-3^{D_j}T_j}{2^{N_j}}.
$$

Here $A_j$ is the integer carry of the complete intervening word.
Nested source residues give

$$
r_{j+1}=r_j+2^{N_j+1}e_j,\quad 0\le e_j<2^{K_j},
$$

$$
2^{K_j}b_{j+1}=3^{D_j}b_j+A_j+2\,3^{S_{j+1}}e_j. \tag{1}
$$

For two consecutive blocks the composed carry and digit are

$$
A^{(2)}=3^{D_{j+1}}A_j+2^{K_j}A_{j+1},\qquad
e^{(2)}=e_j+2^{K_j}e_{j+1}.
$$

For three they are

$$
A^{(3)}=3^{D_{j+1}+D_{j+2}}A_j
+2^{K_j}3^{D_{j+2}}A_{j+1}
+2^{K_j+K_{j+1}}A_{j+2},
$$

$$
e^{(3)}=e_j+2^{K_j}e_{j+1}
+2^{K_j+K_{j+1}}e_{j+2}.
$$

Equation (1) then holds with the summed K and D and these composed
quantities. Omitting a shallow letter changes both A and the cell.
For comparison, at every clock the residue modulo $2^N$ has a single
bit lift, whose normalized carry formula has coefficient 1; using
that coefficient at odd banks would lose the extra factor 2 in (1).

If $M<2^B$, then $r_j=M$ and $e_j=0$ once $N_j+1\ge B$.
Conversely eventual zero digits at an unbounded sequence of banks fix
a nonnegative integer source. This is the precise ordinary-size input.
A changing realization at each horizon or a rational source cannot
replace the one M.

## The pd interface

Write $d_N=v_2(x_N+1)$ and
$E_N=\max_{t\ge0}(3d_{N+t}-2t)$. On a positive integer orbit this
future maximum is finite and attained: $x_{N+t}+1\le(3/2)^t(x_N+1)$
and $3\log_2(3/2)<2$. A time is pd exactly when $E_N=3d_N$.
For a run with r odd letters remaining and first-zero envelope F,

$$
E_N=\max(3r,F-2r),\qquad N\text{ is pd}\iff5r\ge F. \tag{2}
$$

On this finite-envelope domain, H1 is equivalently $E_N\to\infty$,
or the first-zero envelopes tending to infinity. Indeed a future
maximizer is itself pd. Conversely, after a late pd time p of positive
depth, $E_{p+1}\ge3(d_p-1)$. At every non-pd time k the recurrence
$E_k=\max(3d_k,E_{k+1}-2)$ gives $E_{k+1}=E_k+2$.
Hence between sufficiently late pd times of large depth E also stays
large. In run form (2) this is equivalent to the first-zero condition,
including ties. Positive integer
integrality also supplies $x_N+1\ge2^{d_N}$; this inequality can fail
on a rational orbit with its 2-adic depth.

## The available source-height budget

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies a uniform reciprocal bound for one distinct positive integer orbit prefix]],
at its recorded author standing. With lower state floor 1, its bound is

$$
\sum_{k=0}^L\frac1{x_k}\le K,
\qquad K=\frac8{1-2^{-1/40}}.
$$

The proof counts length-k parity residues, separates words with more
than $3k/5$ odd steps, and maps the other starting indices to their
distinct actual k-step endpoints. The final k indices are charged
separately. This is injectivity on the given orbit, not global
injectivity of the map. The original M is not a lower floor for later
states; descent below M is allowed.

Since

$$
\frac{M+\tau_N}{M}
=\prod_{\substack{k<N\\w_k=1}}\left(1+\frac1{3x_k}\right),
$$

L6000 gives $\log((M+\tau_N)/M)\le K/3<160$. The last numerical
bound follows from the exact certificate $60^{40}<2\,59^{40}$.
Using $\mathrm e<3$ and $3^5<2^8$ yields the coarse rational ceiling

$$
M+\tau_N<2^{256}M<2^{B+256}. \tag{3}
$$

A divergent integer orbit has distinct states, so this holds at every
prefix. Thus $\tau_N$ has a finite limit and $\mu_N\to\infty$.
Neither is a new result of the present construction.
[[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|L3195 supplies the weaker H1-specific harmonic carry mechanism]],
and [[theory/g1_tower/L3196_slow_h1_no_integer_realizer/_index|L3196 excludes slow bank multipliers by distinct-state counting]].
The [payment analysis](failed_suppliers.md) explains the terminal and
ranking terms when that harmonic mechanism is used here.

## Full-height quotient cells

Choose the same integer H at every clock, with $H\ge M$. Define

$$
C_N=3^{S_N}H+T_N+2^N,\quad L_N=\lceil\log_2 C_N\rceil,
\quad \ell_N=L_N-N,
\quad f_N=\frac{2^N\rho_N-T_N}{3^{S_N}},
$$

where $\rho_N$ is the least source residue of $w[N:L_N]$.
[[theory/g1_tower/coherent_carry/L12607_full_height_cells/_index|L12607 proves nested total precision and the exact integer-cell equivalence]]:
$f_N\in\mathbb Z\cap[1,H]$ exactly when the original source residue
modulo $2^{L_N}$ lies in $[1,H]$. It also proves the complete price

$$
\Delta f_N=\frac{2^{L_N}}{3^{S_N}}v_N
-\frac{2^{L_{N+1}}}{3^{S_{N+1}}}k_N. \tag{4}
$$

Here v is the suffix-extension digit and k is the discarded quotient;
neither may be omitted. A nonzero change between real candidates in
$[1,H]$ occurs on an odd step and has full new denominator
$3^{S_{N+1}}$. Nevertheless the refutation of
[[theory/g1_tower/coherent_carry/L12608_real_cell_integrality/_index|L12608]]
exhibits rational completions surviving every real interval test.
Real bounds do not enforce the integer condition.

The constant budget (3) implies

$$
H<\frac{C_N}{3^{S_N}}=H+\tau_N+\frac1{\mu_N}<2^{257}H.
$$

Thus $L_N-S_N\log_2 3$ has an original-height-bounded offset.
This does not create finitely many exact cells: the denominator
$3^{S_N}$ and the binary residue continue to change. Rounding this
interval discards the integrality condition that (4) must exploit.

## Whole argument and remaining links

1. Assume a divergent positive integer orbit satisfies H1, and retain
   its one original M and bit bound B. Equations (1)--(2) apply.
2. Its source digits eventually vanish by ordinary size. The known
   reciprocal bound pays the carry by (3), and restricts the problem
   to expanding multipliers with bounded normalized carry.
3. Exact growing suffix cells retain source integrality and pay every
   extension and discarded quotient by (4). This is an identity, not
   an H1 drift theorem.
4. [[theory/g1_tower/coherent_carry/L12610_h1_depth_average/_index|L12610 supplies unbounded average accumulated depth along complete pd run ends]].
   [[theory/g1_tower/coherent_carry/L12612_actual_word_phase/_index|L12612 constructs a finite actual-word potential with an original-height bound and exact even-step accounting]].
5. **[GAP 1]** Pay the remaining signed odd and changed-endpoint bill
   from one original height, as specified in
   [[theory/g1_tower/coherent_carry/L12613_original_height_odd_bill/_index|L12613]].
   This would bound the depth average and contradict step 4, proving
   L527. It is an unproved sufficient estimate, with no asserted
   converse or independently confirmed strict weakening.

The unrestricted assertion that H1 forces cofinally nonzero original
lifts is equivalent to the intended exclusion. That equivalence is
not a no-potential theorem. The [native dual interface](native_interfaces.md)
identifies canonical ternary carries with the same original binary
digits. The [floor failures](failed_suppliers.md) and
[virtual-phase failures](phase_repairs.md) distinguish exact
counterexamples from the remaining original-source estimate.

A narrower remaining test is a saturated pair of consecutive pd run
heads. For $x=2^du-1$, followed by its d odd letters and a complete
word v of length a and odd count q, let the next head be
$x'=2^{d'}u'-1$. If $C_v$ is the ordinary carry of v, set
$H_v=2^a-3^q+C_v>0$. Then

$$
2^{a+d'}u'=3^{q+d}u+H_v,\qquad
u\equiv-H_v3^{-(q+d)}\pmod{2^{a+d'}}. \tag{5}
$$

In the late H1 case where the first-zero envelope is positive, the
necessary pd inequalities are $2a<3d'$ and $3d'\le5d+2a$.
Without that positive-envelope guard, intervening pd zeroes can
invalidate the first inequality. For bounds $u\le2^{\kappa d}$,
$u'\le2^{\kappa d'}$ and $d'\ge\eta d$ with $\kappa<\eta$,
there is at most one u in each exact cell. **[GAP 2]** Uniform avoidance
of those eligible residues at sufficiently large d is unknown. There
is an exact eligible small cell
$d=d'=9,u=73,u'=37,v=01001100000,H_v=2119$; any exclusion must
allow it. The [fixed-run interface](native_interfaces.md) gives a
conditional contraction when the number of odd runs inside v is
bounded, using L5196 at its recorded standing. The growing-run case
remains open. Even an eventual relay theorem would leave the
unsaturated part of GAP 1.

The [completed source-payment tests](quotient_payment.md) retain
complete contact cells, repeated defects, exact normalized quotients
and primitive denominators. They leave the cumulative signed switch
unpaid. The universal estimate is equivalent to bounded accumulated
depth and fresh-depth second-moment bounds, with changed constants.
Separate floors with arbitrary consecutive-block memory still admit
a formal H1 ramp. Simultaneous compatibility with the same actual
integer source must supply the additional inequality; a new name
for that unknown bound is not a construction of it.

## Controls

For $3x-1$, the cycle $5,7,10$ has word 110, return equation
$8x'=9x-5$, and stabilized positive source 5. Its native depths
$v_2(x-1)$ are $2,1,0$, so H1 fails. Negating this cycle in the
$3x+1$ map makes its source negative, whose nonnegative residues do
not stabilize. The sign of the carry must also be retained.

For $5x+1$, the cycle $1,3,8,4,2$ has word 11000, return equation
$32x'=25x+7$, and stabilized source 1. Depths in $3x+1$ coordinates
are $2,1,0,0,0$. The multiplier comparison $27<32$ used in the
pd financing becomes $125>32$. L6000's compression also fails to
transfer: it would need a parity threshold above $1/2$ and below
$\log_5 2$ simultaneously. The cycles fail the distinct-orbit
premise in addition to H1.

The rational source $-1/11$ has word $100(110000)^\infty$ and
enters the positive rational cycle
$4/11,2/11,1/11,7/11,16/11,8/11$. At $1/11$, the depth is 2 but
the odd unit of $x+1$ is $3/11<1$. Integer floors and the distinct
integer residue census cannot be used on it.

For original source seven, the bank unit forms at $N=0,4,7,11$ are

$$
U_0(M)=\frac{M+1}{8},\quad U_1(M)=\frac{27M+35}{32},\quad
U_2(M)=\frac{81M+201}{256},\quad U_3(M)=\frac{243M+2395}{4096}.
$$

Their signed combination
$9\cdot629U_0-963U_1+295U_2+195U_3$
is exactly $9(M-7)/4096$. The u of the source-seven control denotes
this unchanged original M, not a later unit. The zero at seven
therefore remains an exception to any nonzero-gain assertion.

The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/_index|retained checker]]
reconstructs these controls and the exact cells. Its finite checks
do not establish GAP 1 or GAP 2.
