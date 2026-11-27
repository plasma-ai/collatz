---
name: theory/g0_cycles/unit_support/L10156_linked_padding_defects/_proof
desc: |
  Defect propagation and event telescoping, with an exact whole-old-conductor cancellation control.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L10156_linked_padding_defects/_proof

***



Index a nonempty word by i=0,...,k-1 and set E_i=sum_(j<i) a_j and A=sum_i a_i.
For multiplier m, its affine numerator and conductor are

    C_w=sum_i m^(k-1-i)2^E_i,  D_w=2^A-m^k.

Its periodic starting value at offset q is x_0=q*C_w/D_w whenever D_w is
nonzero. These definitions also give C_empty=D_empty=0.

For source offset q and seeds of exponent 2, put b_i seeds after source row i,
B=sum b_i, and

    L_i = sum_(j>i)(1+b_j),
    F_i = sum_(j<=i)(a_j+2b_j) - 2b_i,
    D_B = 2^(A+2B)-3^(k+B).

Then the linked-cut identity is:

    D_B (x'_0-n_0) =
       -sum_i (n_(i+1)-q)(4^b_i-3^b_i) 3^L_i 2^F_i.       (A)

In x-q coordinates, each seed multiplies by 3/4. Its new defect is the
source coordinate times 1-(3/4)^b_i. Propagating each defect through all
later branches and dividing by 1-3^(k+B)/2^(A+2B) gives (A), including the
factors before and after each cut. For an ordinary source its right-hand
side is an integer, so integrality is exactly divisibility of that sum by
D_B. This reformulates the complete divisibility requirement without solving it.

Hand check with two distinct seed positions:

    q=47, source word (1,1,1,4), states (65,121,205,331),
    b=(1,0,1,0), padded word (1,2,1,1,2,4), D_B=1319.

The two nonzero summands are 11988 and 27264. Consequently

    x'_0 = 65 - 39252/1319 = 46483/1319.

All padded states, checked through every literal branch, are

    (46483,100721,91039,167555,282329,227245)/1319.

For the event identity, put K_w=sum_i(4-2^a_i)3^(k-1-i)2^E_i. The induction is short:

    K_(w a)=3K_w+(4-2^a)2^A,
    C_(w a)=3C_w+2^A,
    D_(w a)=2^a 2^A-3^(k+1).

Starting from the empty word, these give K_w=C_w-D_w. Hence
(x_0-1)D_w=K_w. This is the claimed word-only identity.

The exact generalization clarifies its control behavior. For multiplier m,
seed exponent s, and fixed seed h=q/(2^s-m),

    K_w^(m,s) = sum_i(2^s-2^a_i)m^(k-1-i)2^E_i
              = (2^s-m) C_w-D_w,
    (x_0-h)D_w = h K_w^(m,s).

The same induction proves it. The complete finite check covers every word
of length 1 through 6 on exponents 1 through 4 for (m,s,q) equal to
(3,2,1), (3,1,-1), (5,3,3), (7,3,1), and (3,2,47): 27,300 identities.
It is not a sign or unit separator.

### Two inferences from these identities are not warranted

**False as an algebraic inference:** coprime old and new conductors erase
source residue information. If D n=C and gcd(D,D')=1, the equation gives
n=C D^(-1) modulo D'; it does not erase it. For example 5 n=95 fixes
n=19 modulo 47. For an ordinary cyclic source the linked equations among
all n_i remain available modulo D'. The conductor-gcd identity restricts
common factors; it is not an independence theorem about those correlated
residues. This is the scope of the conductor calculation.

**Unproved:** a word-only fixed-point formula excludes all source-conditioned
selectors. A source supplies an integral word and correlated states, not
an arbitrary multiset selected independently of its integrality. Eliminating
those states algebraically is a representation change. It does not prove that
no conditional relation between old and new words exists. The event identity shows where
the new integrality test is evaluated, not that every route to that test fails.
No new supplier is inferred from this correction.

## Adaptive seed counts

If a source period is the identity modulo its conductor D, take
B=ord_D(4/3). Then B seeds are also the identity there. Any shuffle of whole
period maps with those seeds makes both the new conductor and the new
offset-weighted numerator q*C divisible by D.
This genuinely uses an ordinary source; it must not be dismissed as an
absence of residue information. The quotient conductor remains.

The exact control uses the ordinary offset-59 source

    word (1,2,2,2,2,1), D=295,
    states (361,571,443,347,275,221), B=ord_295(4/3)=116.

Take two source periods and split the 116 seeds between them as
(0,116), (58,58), or (116,0). Every old factor of 295 cancels in every case.
Their remaining denominators have respectively 244, 121 and 244 bits;
none is 1. The middle pattern repeats one shorter block. These are explicit
counterexamples to old-factor cancellation implying integral normalization
on the ordinary offset domain.

**Standing:** the cancellation operation is proved, its proposed sufficiency
is false on this control, and source-forced cancellation of the entire new
conductor is still open on the unit-positive domain. Arbitrary distributed
cuts or global rearrangements are not excluded by this control.



## Verification

The shared entry point reconstructs the two-cut offset-47 example, all 27,300
event identities in the stated finite domain and the three order-based offset-59
controls. It computes every literal equation and the reduced denominators afresh.
The identities are proved algebraically above; their finite tests do not replace
the proof or certify any universal positive-unit selector.
