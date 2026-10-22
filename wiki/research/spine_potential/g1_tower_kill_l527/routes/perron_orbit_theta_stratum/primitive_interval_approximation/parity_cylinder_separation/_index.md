---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation
title: Arithmetic separation of parity cylinders
desc: |
  Fixed-denominator parity cylinders give an exact lower bound for
  a literal plateau value. Uniform separation from small signed
  integers is a sufficient route for arbitrary logarithmic-depth
  choices; its cofinal arithmetic estimate remains open.
tags: []
sources: []
created: 2026-10-21T17:26:23Z
updated: 2026-10-21T17:34:02Z
---

# Arithmetic separation of parity cylinders

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/carry_states|carry_states]]: The normalized digit carries are bounded over the reals but have
growing ternary denominators once d exceeds v_3(B). Terminal
residues then distinguish all binary histories. Exact address coding
has no finite-state realization, even at one fixed depth.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/evidence/_index|evidence/]]: Exact exhaustive minima, actual finite trajectories and complete
bounded-height joins check the parity-cylinder interfaces.
All witnesses and endpoint qualifications are retained; no
cofinal estimate follows from these finite computations.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/finite_results|finite_results]]: Exhaustive minima at four plateau lengths retain every minimizing
word and its endpoint qualifications. Complete height-constrained
searches extend the finite test to length 128 without an
asymptotic conclusion.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/height_search|height_search]]: Two exact residue lists and cyclic interval queries enumerate all
small signed numerators. A short forced continuation gives finite
separation certificates. A uniform cofinal supply of such
certificates remains open.

***

This is an editable, author-recorded research sketch by Plasma AI.
The cleared hop law and its fixed-seed consumer hold. The prescribed
finite minima pass the separation test, and an exact height-constrained
construction extends finite testing to longer plateaus. An attempted
finite carry-state closure fails for an explicit arithmetic reason.
The uniform cofinal separation estimate itself remains open.

Its target is the entire arbitrary-choice logarithmic-depth family of
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824,
Section 6]], whose DIV*/TENDING membership is established there at
author standing. No rational-seed exclusion for this whole family is
asserted. The general [[theory/spine_potential/L527_g1_tower_kill/_index|L527
target]] remains separate.

## Exact objects and proposed implication

Write alpha=log_2(3). For every infinite binary sequence b retain

```text
d_j=floor(log_2(j+1))+6,
g_j=floor((alpha-1)d_j)-2+b_j,
w=1^(d_0)0^(g_0)1^(d_1)0^(g_1)... .
r_0=0,                 r_(j+1)=r_j+d_j+g_j.
```

At n>=1 put M=2^n, k=M-1, d=n+6, D=3^d,
a=floor(log_2 D)-2, x=2^a and F=D-2^d. The M runs
k through 2M-2 have depth d; the next run has depth d+1.
In formulas on this plateau, b_i denotes the global choice b_(k+i).
Set

```text
s_j=sum_(i<j)b_i,       c_j=2^s_j,
T_b=sum_(j<M)c_j x^j D^(M-1-j),
N_b=2^(aM+s_M),
R_b(B)=(-B F T_b (D^M)^(-1)) mod N_b,
Delta_b(B)=min(R_b(B),N_b-R_b(B)).
```

Here B is one fixed positive odd integer, R lies in [0,N_b),
and the inverse is modulo N_b. The final bit enters N_b but not T_b.

The shortcut map has odd branch (3y+1)/2 and even branch y/2.
For y=Y/B with B odd, its parity is the parity of Y, so the same
formulas define the hypothetical rational orbit.
Its run law, as in [[theory/g1_tower/L577_anchor_clearance_reduction/_proof|L577]],
gives T^d(y)=(D y+F)/2^d. Following g=a-d+b even steps gives

```text
2^(a+b_j)Y_(k+j+1)=D Y_(k+j)+B F,     0<=j<M,
Y_l=B y_l.
```

Iterating this equality proves the finite identity

```text
D^M Y_k=-B F T_b+N_b Y_(k+M).                 (1)
```

The literal value is y_k=Z_k-1 in L824's normalization. For a
hypothetical fixed rational original seed nu=p/B, its finite prefix
divisibility gives Y_k in Z and

```text
|Y_k|<=2^E_k (|p|+2B),
E_k=alpha sum_(j<k)d_j-r_k,       k<=E_k<3k.    (2)
```

For completeness, let A_k=sum_(j<k)d_j. Define the ordinary
shortcut carry by C_0=0 and C_(t+1)=3^(w_t)C_t+w_t 2^t, and put
r=r_k. The prefix identity is
2^r Y_k=3^A_k p+B C_r. Each run contributes
2^(-E_j)[1-(2/3)^d_j] to C_r/3^A_k. Since
E_(j+1)-E_j=(alpha-1)d_j-g_j lies in (1,3), this sum is below
sum_(j>=0)2^(-j)=2. Taking absolute values proves (2), for either
sign of p. Rationality in Z_2 gives the divisibility; a positive
integer realization is not required.

These are the elementary fixed-denominator and height interfaces of
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824,
Sections 1, 3 and 6]], also used in the
[literal-exclusion composition](../literal_exclusion_interfaces.md).
No infinite real sum is identified with a 2-adic seed.

Equation (1) implies |Y_k|>=Delta_b(B). Therefore the proposed theorem

```text
for every fixed odd B>0, there exist epsilon>0 and cofinally many n
such that min_(b in {0,1}^M) Delta_b(B)>2^((3+epsilon)M)             (3)
```

would contradict (2) for every infinite choice stream. The same B,
the same stream, and those same windows are used throughout.
The theorem (3) is open. A sufficient weaker alternative is unbounded
Delta_(b-window)(B)/2^E_k along the actual windows of each hypothetical
fixed rational seed. Unrelated cofinal sets cannot be intersected.

## Literal compatibility

The congruence in (1) specifies the finite parity word of length
aM+s_M. It does not specify the parity of the following position.
All its integer representatives, interpreted as numerators over B,
have the stated parity prefix. One elementary proof works for any
finite parity word: the formal affine numerator is integral after
L steps exactly when its initial numerator belongs to the word's
residue modulo 2^L. Reducing the congruence modulo 2 forces the
first prescribed parity, because B and 3 are odd. Perform that
shortcut step, divide the congruence by 2, and repeat. This proves
the assertion by induction, independently of any infinite realizer.

Requiring the terminal value to be odd
refines the modulus to 2N_b and the residue to

```text
(N_b B-B F T_b)(D^M)^(-1) mod 2N_b.
```

Requiring the next exact depth d+1 instead refines it to

```text
[N_b B(2^(d+1)-1)-B F T_b](D^M)^(-1)
    mod [N_b 2^(d+2)].                          (4)
```

These are finite suffix conditions. Neither gives a genuine global
past, compatibility with the fixed original seed p/B, or an infinite
realizer. Small raw residues cannot be discarded without specifying
which additional condition rejects them.

## Editable proof sketch and its held links

1. **Literal reduction, held at author standing.** Derive (1) from
   individual odd and even shortcut steps; use (2) for the same
   fixed original rational seed. The resulting lower bound is the
   least absolute representative of the actual cylinder, with no
   freedom to change B or to replace y by y+1.
2. **First failure test, completed.** The [finite census](finite_results.md)
   exhausts M=2,4,8,16 for each of B=1,3,5,7. Every raw minimum
   exceeds 2^(6M) on this finite domain. The retained witnesses
   include all ties, exact moduli and residues, and the distinct
   terminal-odd and next-depth refinements. They supply no cofinal
   set and no infinite realization.
3. **Exact finite-state closure, refuted in its stated model.** The
   [carry-state argument](carry_states.md) proves that the bounded
   real carries acquire reduced denominators 3^(dj-v_3(B)) when
   d>v_3(B), as holds eventually for each fixed B. An
   exact sequential transducer for the stationary address map needs
   distinct states at every depth and, when d>v_3(B), for every
   word at one depth. Bounded real size does not close a finite
   graph. This does not exclude a finite-horizon or height-aware
   decision procedure.
4. **Height-aware construction, held for finite inputs.** The
   [join of two prefixes](height_search.md) enumerates every small
   signed integer in a short prefix, then continues that same
   integer through its forced gaps. For H=2^(25M/8), a cofinal
   absence of witnesses after J=ceil(4M/a) runs would already
   imply (3) with epsilon=1/8. The finite tests use
   H=2^(floor(25M/8)) at M=2,4,8,16,32,64,128 for the four
   tested B, and exclude those intervals. The list size and
   arithmetic state still grow.
5. **Open arithmetic supply.** Prove a uniform gap for the exact
   cyclic interval queries in that construction, or prove a weaker
   lower bound along the actual fixed-seed windows. Only then use
   the same-window comparison with (2). No later link replaces
   this missing arithmetic estimate.

The next discriminating construction is a sound interval cover for
the two prefix lists, retaining their exact inverses, long-gap counts,
signed height interval and common B. It must certify every resulting
integer's rejection before J on cofinally many scales. The retained
finite hit lists are concrete countertests for any proposed cover.
A cover that fills the residue circle, or merges future functions
without a proved error bound, supplies no separation.

## Scope, slack and current standing

The next estimate must control the least absolute representative,
not the number or measure of cylinders. Exact finite enumeration is
a failure test for a proposed estimate, and cannot prove (3).
The arithmetic of the ordered two-branch affine compositions must
remain coupled to the same numerator and denominator.

There is slack in (3): it uses all words, the ceiling 3k instead
of actual E_k, and only the raw finite cylinder instead of the
fixed original seed's past and future compatibility. The shorter
J-run statement is stronger still. None is shown necessary or
equivalent to the logarithmic-family exclusion or to L527. A
weaker compatible-window estimate may therefore remain useful when
a uniform all-word statement fails. Its quantifiers must still
refer to one fixed seed and the same cofinal windows.

The [evidence](evidence/_index.md) is exact finite author evidence.
No independent review, formal verification, or tier promotion is
claimed. The literal-exclusion interface retains the fixed-seed
consumer; the [G1 route](../_index.md) retains the missing arithmetic
supply and the broader composition. This exploration supplies neither
the cofinal estimate nor a new exclusion of an infinite choice stream.
